import os
import shutil
import threading
import traceback
import uuid

from flask import current_app, render_template, request, send_file

from app.services import ai, downloader, extractor, renderer

_PICKER_SAFETY_DELAY = 3600


def _tmp_job_dir(job_id: str) -> str:
    return os.path.join(current_app.config["TMP_DIR"], job_id)


def _output_job_dir(job_id: str) -> str:
    return os.path.join(current_app.config["OUTPUT_DIR"], job_id)


def _frame_url(base_url: str, job_id: str, filename: str) -> str:
    return f"{base_url}/frames/{job_id}/{filename}"


def _static_frame_url(base_url: str, video_id: str, filename: str) -> str:
    return f"{base_url}/static/frames/{video_id}/{filename}"


def schedule_cleanup(path: str, delay: int):
    def _cleanup():
        shutil.rmtree(path, ignore_errors=True)

    timer = threading.Timer(delay, _cleanup)
    timer.daemon = True
    timer.start()


def _error_response(title: str, exc: BaseException, status: int):
    current_app.logger.exception("Erro (%s): %s", title, exc)
    message = str(exc) or "Falha desconhecida."
    if current_app.debug:
        tb = traceback.format_exception(type(exc), exc, exc.__traceback__)
        message = message + "\n\n" + "".join(tb)
    return (
        render_template("partials/error.html", title=title, message=message),
        status,
    )


def _invalid_path_part(value: str) -> bool:
    return ".." in value or "/" in value or "\\" in value


# ---------------------------------------------------------------------------
# generator views
# ---------------------------------------------------------------------------


def index():
    templates = renderer.list_templates()
    return render_template("index.html", templates=templates)


def analyze():
    youtube_url = request.form.get("youtube_url", "").strip()

    if not youtube_url:
        return (
            render_template(
                "partials/error.html",
                title="URL obrigatória",
                message="Informe a URL do vídeo do YouTube para analisar.",
            ),
            400,
        )

    job_id = uuid.uuid4().hex
    tmp_job_dir = _tmp_job_dir(job_id)
    os.makedirs(tmp_job_dir, exist_ok=True)

    base_url = request.host_url.rstrip("/")

    try:
        video_info = downloader.get_video_info(youtube_url)
        try:
            downloader.validate_video(video_info)
        except RuntimeError as exc:
            schedule_cleanup(tmp_job_dir, _PICKER_SAFETY_DELAY)
            return _error_response("Vídeo não suportado", exc, 400)

        video_id = video_info["id"]
        video_path = downloader.download_video(
            youtube_url,
            current_app.config["MEDIAS_DIR"],
            video_id,
        )
        duration = video_info.get("duration") or 0
        frames = extractor.extract_frames(
            video_path,
            current_app.config["FRAMES_DIR"],
            video_id,
            duration,
            current_app.config["FRAME_INTERVAL"],
            current_app.config["MAX_FRAMES"],
        )
        ai_result = ai.analyze_frames(
            frames,
            video_info.get("title", ""),
            current_app.config["OPENROUTER_API_KEY"],
            current_app.config["OPENROUTER_MODEL"],
        )
    except (ValueError, RuntimeError, FileNotFoundError) as exc:
        schedule_cleanup(tmp_job_dir, _PICKER_SAFETY_DELAY)
        return _error_response("Erro ao analisar", exc, 500)
    except Exception as exc:
        schedule_cleanup(tmp_job_dir, _PICKER_SAFETY_DELAY)
        return _error_response("Erro inesperado", exc, 500)

    suggested_frames = [
        {
            "index": sf["index"],
            "filename": sf["filename"],
            "score": sf.get("score", 0),
            "reason": sf.get("reason", ""),
            "url": _static_frame_url(base_url, video_id, sf["filename"]),
        }
        for sf in ai_result.get("suggested_frames", [])
    ]

    all_frames = [
        {
            "filename": os.path.basename(f),
            "url": _static_frame_url(base_url, video_id, os.path.basename(f)),
        }
        for f in frames
    ]

    best_filename = ai_result["best_frame_filename"]
    best_frame = {
        "index": ai_result["best_frame_index"],
        "filename": best_filename,
        "url": _static_frame_url(base_url, video_id, best_filename),
    }

    templates = renderer.list_templates()

    schedule_cleanup(tmp_job_dir, _PICKER_SAFETY_DELAY)

    return render_template(
        "partials/picker.html",
        job_id=job_id,
        video_id=video_id,
        video_info=video_info,
        ai=ai_result,
        best_frame=best_frame,
        suggested_frames=suggested_frames,
        all_frames=all_frames,
        templates=templates,
        default_accent="#FAFF00",
    )


def render_job():
    job_id = request.form.get("job_id", "").strip()
    video_id = request.form.get("video_id", "").strip()
    selected_frame = request.form.get("selected_frame", "").strip()
    title = request.form.get("title", "").strip()
    subtitle = request.form.get("subtitle", "").strip()
    eyebrow = request.form.get("eyebrow", "").strip()
    accent_color = request.form.get("accent_color", "#FAFF00").strip() or "#FAFF00"
    template_ids = request.form.getlist("template_ids")

    tmp_job_dir = _tmp_job_dir(job_id)
    output_dir = _output_job_dir(job_id)

    if not job_id or not video_id or not selected_frame:
        return (
            render_template(
                "partials/error.html",
                title="Dados insuficientes",
                message="Selecione um frame e informe o job para gerar as thumbnails.",
            ),
            400,
        )
    if not template_ids:
        return (
            render_template(
                "partials/error.html",
                title="Selecione um template",
                message="Escolha pelo menos um template de thumbnail para gerar.",
            ),
            400,
        )

    frames_dir = os.path.join(current_app.config["FRAMES_DIR"], video_id)
    selected_path = os.path.join(frames_dir, selected_frame)

    if _invalid_path_part(selected_frame) or _invalid_path_part(video_id):
        return (
            render_template(
                "partials/error.html",
                title="Frame inválido",
                message="Nome de frame inválido.",
            ),
            400,
        )
    if not os.path.isfile(selected_path):
        return (
            render_template(
                "partials/error.html",
                title="Frame não encontrado",
                message="O frame selecionado não está mais disponível. Refaça a análise do vídeo.",
            ),
            404,
        )

    os.makedirs(output_dir, exist_ok=True)

    base_url = request.host_url.rstrip("/")

    try:
        logo_url = ""
        logo_file = request.files.get("logo")
        if logo_file and logo_file.filename:
            ext = os.path.splitext(logo_file.filename)[1].lower() or ".png"
            os.makedirs(tmp_job_dir, exist_ok=True)
            logo_path = os.path.join(tmp_job_dir, f"logo{ext}")
            logo_file.save(logo_path)
            logo_url = _frame_url(base_url, job_id, f"logo{ext}")

        context = {
            "image_url": _static_frame_url(base_url, video_id, selected_frame),
            "title": title,
            "subtitle": subtitle,
            "eyebrow": eyebrow,
            "accent_color": accent_color,
            "logo_url": logo_url,
        }

        rendered = renderer.render_all_templates(
            context, output_dir, template_ids=template_ids
        )
    except (ValueError, RuntimeError, FileNotFoundError) as exc:
        schedule_cleanup(tmp_job_dir, current_app.config["CLEANUP_DELAY"])
        return _error_response("Erro ao gerar", exc, 500)
    except Exception as exc:
        schedule_cleanup(tmp_job_dir, current_app.config["CLEANUP_DELAY"])
        return _error_response("Erro inesperado", exc, 500)

    all_frames = [
        {
            "filename": os.path.basename(f),
            "url": _static_frame_url(base_url, video_id, os.path.basename(f)),
        }
        for f in sorted(
            os.path.join(frames_dir, x)
            for x in os.listdir(frames_dir)
            if x.startswith("frame_") and x.endswith(".jpg")
        )
    ]

    selected_frame_url = _static_frame_url(base_url, video_id, selected_frame)

    schedule_cleanup(tmp_job_dir, current_app.config["CLEANUP_DELAY"])

    return render_template(
        "partials/result.html",
        job_id=job_id,
        selected_frame=selected_frame,
        selected_frame_url=selected_frame_url,
        rendered=rendered,
        all_frames=all_frames,
        context=context,
    )


def download(job_id: str, template_id: str):
    output_dir = _output_job_dir(job_id)
    file_path = os.path.join(output_dir, f"{template_id}.jpg")
    if not os.path.isfile(file_path) or _invalid_path_part(template_id):
        return (
            render_template(
                "partials/error.html",
                title="Arquivo não encontrado",
                message="A thumbnail solicitada não está disponível.",
            ),
            404,
        )
    return send_file(
        os.path.abspath(file_path),
        as_attachment=True,
        download_name=f"{template_id}.jpg",
        mimetype="image/jpeg",
    )


def frames(job_id: str, filename: str):
    job_dir = _tmp_job_dir(job_id)
    file_path = os.path.join(job_dir, filename)
    if (
        not os.path.isfile(file_path)
        or _invalid_path_part(filename)
        or _invalid_path_part(job_id)
    ):
        return (
            render_template(
                "partials/error.html",
                title="Arquivo não encontrado",
                message="O arquivo solicitado não está mais disponível.",
            ),
            404,
        )
    return send_file(os.path.abspath(file_path))