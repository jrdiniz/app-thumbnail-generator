# AGENTS.md — Blueprint Thumbnail

## Propósito

Blueprint principal da aplicação **YouTube Thumbnail Generator**. 2-stage flow: URL → AI analysis + frame selection → thumbnail rendering.

## Estrutura

```
app/blueprints/thumbnail/
├── __init__.py        # Objeto `bp` (Blueprint) + registro de URL rules
├── thumbnail.py       # View functions (index, analyze, render_job, download, frames)
└── templates/
    ├── index.html             # Formulário slim (só URL)
    └── partials/
        ├── picker.html         # Seleção de frame + customização + templates
        ├── result.html         # Thumbnails geradas + frame em destaque
        └── error.html          # Erro (400/404/500)
```

## Rotas

| Método | Path | View | Descrição |
|---|---|---|---|
| `GET` | `/` | `index()` | Formulário slim: URL input → POST `/analyze` |
| `POST` | `/analyze` | `analyze()` | Valida (dur>180s, 16:9), download (cache), extrai frames, IA → `picker.html` |
| `POST` | `/render` | `render_job()` | Render frame escolhido + customização → `result.html` |
| `GET` | `/download/<job_id>/<template_id>` | `download()` | Download da JPG gerada |
| `GET` | `/frames/<job_id>/<filename>` | `frames()` | Serve arquivos temporários do job (logos) de `tmp/<job_id>/` |

## Fluxo

### `/analyze`
1. Valida URL; `get_video_info` → valida duração **> 180s** e **16:9** (tolerância `abs(aspect - 16/9) < 0.05`)
2. `download_video(url, MEDIAS_DIR, video_id)` — cache em `app/static/medias/<video_id>.mp4`
3. `extract_frames(video, FRAMES_DIR, video_id, duration, interval, max)` — timestamp-based, mínimo 6, cache em `app/static/frames/<video_id>/`
4. `analyze_frames(...)` → `best_frame` + `suggested_frames` (top 5)
5. Retorna `partials/picker.html` (análise + radio-cards + customização preenchida com sugestões IA)
6. Timer safety-net 1h em `tmp/<job_id>/`

### `/render`
1. Recebe `job_id`, `video_id`, `selected_frame` (filename), customização + `template_ids[]`
2. Valida frame em `app/static/frames/<video_id>/<selected_frame>`
3. `render_all_templates(context, output, template_ids)` — Playwright
4. Agenda limpeza de `tmp/<job_id>/` (10 min) — vídeo/frames cache persistidos não são afetados
5. Retorna `partials/result.html`

Erros retornam `partials/error.html` (400 validação, 404 missing, 500 runtime). Views usam `current_app.logger.exception()` — traceback no partial quando `app.debug` é true.

## URL absoluta para Playwright

Playwright carrega HTML via `file://`, então `image_url` e `logo_url` devem ser **HTTP absolutos**:
```python
base_url = request.host_url.rstrip('/')
image_url = f"{base_url}/static/frames/{video_id}/{selected_frame}"
logo_url = f"{base_url}/frames/{job_id}/logo.png"
```
URLs relativas (`/static/frames/...`) quebram porque `file://` não tem host base.
