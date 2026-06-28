import json
import os
import re
import subprocess


YT_DLP_BIN = os.getenv("YT_DLP_BIN", "yt-dlp")

_MIN_DURATION = 180
_ASPECT_TOLERANCE = 0.05
_TARGET_ASPECT = 16 / 9


def _parse_youtube_id(url: str) -> str:
    if not url:
        return ""
    patterns = [
        r"(?:youtu\.be/)([A-Za-z0-9_-]{6,})",
        r"(?:[?&]v=)([A-Za-z0-9_-]{6,})",
        r"(?:embed/)([A-Za-z0-9_-]{6,})",
        r"(?:shorts/)([A-Za-z0-9_-]{6,})",
    ]
    for pat in patterns:
        m = re.search(pat, url)
        if m:
            return m.group(1)
    return ""


def get_video_info(url: str) -> dict:
    cmd = [
        YT_DLP_BIN,
        "--dump-json",
        "--no-playlist",
        "--no-warnings",
        url,
    ]
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=60, check=False
        )
    except FileNotFoundError:
        raise RuntimeError("yt-dlp não encontrado no PATH do sistema.")
    except subprocess.TimeoutExpired:
        raise RuntimeError("Tempo excedido ao obter metadados do vídeo.")

    if result.returncode != 0:
        stderr = result.stderr.strip().splitlines()
        detail = stderr[-1] if stderr else "Verifique se a URL é válida e pública."
        raise RuntimeError(f"Não foi possível obter metadados do vídeo: {detail}")

    try:
        data = json.loads(result.stdout.strip().splitlines()[0])
    except (json.JSONDecodeError, IndexError) as exc:
        raise RuntimeError("Não foi possível ler os metadados do vídeo.") from exc

    width = data.get("width")
    height = data.get("height")
    aspect_ratio = data.get("aspect_ratio")
    if aspect_ratio is None and width and height:
        aspect_ratio = round(width / height, 4)
    video_id = data.get("id") or _parse_youtube_id(url)

    return {
        "id": video_id,
        "title": data.get("title", ""),
        "duration": data.get("duration"),
        "thumbnail_url": data.get("thumbnail"),
        "channel": data.get("channel") or data.get("uploader", ""),
        "width": width,
        "height": height,
        "aspect_ratio": aspect_ratio,
    }


def validate_video(info: dict) -> None:
    duration = info.get("duration")
    if duration is None or duration <= 0:
        raise RuntimeError(
            "Não foi possível determinar a duração do vídeo. Verifique a URL."
        )
    if duration <= _MIN_DURATION:
        raise RuntimeError(
            f"Vídeo muito curto. Apenas vídeos com mais de 3 minutos são suportados "
            f"(este tem {int(duration)}s)."
        )

    aspect = info.get("aspect_ratio")
    width = info.get("width")
    height = info.get("height")
    if aspect is None:
        if width and height:
            aspect = width / height
        else:
            raise RuntimeError(
                "Não foi possível determinar a proporção do vídeo (aspect ratio)."
            )
    if abs(aspect - _TARGET_ASPECT) > _ASPECT_TOLERANCE:
        w = width or "?"
        h = height or "?"
        raise RuntimeError(
            f"Formato não suportado. Apenas vídeos horizontais 16:9 são aceitos "
            f"(este é {w}x{h}, aspect {aspect:.2f})."
        )


def download_video(url: str, medias_dir: str, video_id: str) -> str:
    if not url:
        raise ValueError("URL do YouTube inválida. Forneça um link válido.")
    if not video_id:
        raise ValueError("Não foi possível extrair o ID do vídeo da URL.")

    os.makedirs(medias_dir, exist_ok=True)
    final_path = os.path.join(medias_dir, f"{video_id}.mp4")

    if os.path.exists(final_path) and os.path.getsize(final_path) > 0:
        return os.path.abspath(final_path)

    outtmpl = os.path.join(medias_dir, f"{video_id}.%(ext)s")
    cmd = [
        YT_DLP_BIN,
        "-f",
        "bestvideo+bestaudio/best",
        "--merge-output-format",
        "mp4",
        "-o",
        outtmpl,
        "--no-playlist",
        url,
    ]

    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=900, check=False
        )
    except FileNotFoundError:
        raise RuntimeError("yt-dlp não encontrado no PATH do sistema.")
    except subprocess.TimeoutExpired:
        raise RuntimeError("Tempo excedido durante o download do vídeo.")

    if result.returncode != 0:
        stderr = result.stderr.strip().splitlines()
        detail = stderr[-1] if stderr else "Falha ao baixar o vídeo."
        raise RuntimeError(f"Falha ao baixar o vídeo: {detail}")

    if not os.path.exists(final_path):
        for ext in ("mkv", "webm"):
            candidate = os.path.join(medias_dir, f"{video_id}.{ext}")
            if os.path.exists(candidate):
                raise RuntimeError(
                    f"Vídeo baixado em formato {ext}, esperado mp4. Arquivo: {candidate}"
                )
        raise RuntimeError("Arquivo de vídeo não encontrado após o download.")

    return os.path.abspath(final_path)