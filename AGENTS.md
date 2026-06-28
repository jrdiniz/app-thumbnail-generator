# AGENTS.md — YouTube Thumbnail Generator

## Stack

| Component | Tech |
|---|---|
| Framework | Flask 3.x (Python 3.12), factory pattern + dynamic Blueprint/Extension loading |
| UI | Bootstrap 5.3 + Bootstrap Icons + HTMX 2.x |
| Frontend deps | npm — `app/static/package.json` (bootstrap, bootstrap-icons, htmx.org) |
| Video download | yt-dlp (subprocess) |
| Frame extraction | ffmpeg (subprocess, timestamp-based) |
| Thumbnail rendering | Playwright (sync API, Chromium headless, HTML → 1280×720 JPEG) |
| AI analysis | OpenRouter API (vision model via `chat/completions`) |
| WSGI | Gunicorn |
| Config | `python-dotenv` + Python classes in `config.py` |

## Mandatory rules

1. **Bootstrap 5.3 + Bootstrap Icons** — every UI element uses native Bootstrap classes (`card`, `btn-warning`, `text-warning`, `font-monospace`, `bg-body`, `form-control`). No custom CSS unless Bootstrap lacks the component entirely. The only custom CSS lives in `app/static/css/custom.css` (~11 lines): `template-check:checked + .template-card` (selectable-card highlight) and `htmx-indicator.htmx-request` spinner.
2. **HTMX for all interactivity** — forms, partial loads, filters, everything. No vanilla JS. The one exception was an `onclick` form.reset() replaced with `<a href="/">`.
3. **No Flask-WTF** — pure HTML forms + HTMX attributes + manual validation in views.
4. **npm local** — all JS deps installed via `npm install` inside `app/static/`. Referenced in templates via `url_for('static', filename='node_modules/...')`.
5. **Bootstrap dark theme** — `<html data-bs-theme="dark">` and `<body class="bg-body text-body-secondary">`. No custom background colors in CSS. Accent color is `text-warning` / `btn-warning` (Bootstrap native `#ffc107`).

## Setup

```bash
python3.12 -m venv env && source env/bin/activate
pip install -r requirements.txt
playwright install chromium            # Chromium for Playwright rendering
cd app/static && npm install && cd ../..
cp .env.example .env                   # edit OPENROUTER_API_KEY
flask run
```

Required system binaries: `ffmpeg`, `node` (for npm).

## Environment (.env)

| Variable | Purpose |
|---|---|
| `FLASK_APP=app` | Package name |
| `FLASK_CONFIG_FILE=config.DevelopmentConfig` | Config class |
| `SECRET_KEY` | Flask secret |
| `OPENROUTER_API_KEY` | OpenRouter API key |
| `OPENROUTER_MODEL` | Vision model ID — **check current models via `/api/v1/models`** (IDs are ephemeral; the default `google/gemini-2.5-flash` may go stale) |
| `FRAME_INTERVAL=30` | Target seconds between extracted frames |
| `MAX_FRAMES=20` | Hard cap on frames sent to AI |

## Architecture

### Dynamic loading
`app/__init__.py:create_app()` uses `importlib.import_module()` to load extensions and blueprints listed in `config.py` under `EXTENSIONS` and `BLUEPRINTS` lists. Do not manually import blueprints in the factory.

### Blueprint contract
Each blueprint directory must expose `bp` (a `Blueprint` object) in its `__init__.py`:
```python
bp = Blueprint("name", __name__, template_folder="templates")
view_func.methods = ["GET"]
bp.add_url_rule("/route", view_func=view_func)
```
Register in `config.py` → `BLUEPRINTS = ["app.blueprints.thumbnail"]`.

### Extension contract
Each extension module must expose `init_app(app)`. Register in `config.py` → `EXTENSIONS`.

### Key directories
```
app/
├── blueprints/thumbnail/   # Main blueprint (all routes)
│   ├── thumbnail.py        # View functions (index, analyze, render_job, download, frames)
│   └── templates/          # index.html + partials/ (picker, result, error)
├── services/               # Domain logic, no Flask dependency (except renderer uses current_app)
│   ├── downloader.py       # yt-dlp: get_video_info + download_video
│   ├── extractor.py        # ffmpeg: extract_frames (timestamp-based, min 6 frames)
│   ├── ai.py               # OpenRouter: analyze_frames (base64 image input)
│   └── renderer.py         # Playwright: render_thumbnail + render_all_templates
├── thumbnail_templates/    # Jinja2 HTML templates rendered by Playwright at 1280×720
│   └── <id>/               # Each folder: meta.json + template.html
├── static/                 # npm deps + custom.css + medias/ + frames/ (cached, gitignored)
└── templates/base.html     # Global base template (Bootstrap + HTMX)
config.py                   # Config classes (BLUEPRINTS, EXTENSIONS, all settings)
```

## File storage (crucial for Playwright)

Playwright loads the thumbnail HTML via `file://`, so all image URLs inside templates **must be absolute HTTP URLs**. Relative paths like `/static/frames/...` break because `file://` has no host base.

- **Videos**: cached permanently at `app/static/medias/<video_id>.mp4` (served by Flask static)
- **Frames**: cached permanently at `app/static/frames/<video_id>/` (served by Flask static)
- **Logos**: temporary per-job at `tmp/<job_id>/logo.*` (served by `/frames/<job_id>/<filename>` route)
- **Thumbnail outputs**: `output/<job_id>/` (served by `/download/<job_id>/<template_id>`)

Build absolute URLs using `request.host_url.rstrip('/')`:
```python
base_url = request.host_url.rstrip('/')  # -> http://localhost:5000
image_url = f"{base_url}/static/frames/{video_id}/{filename}"
logo_url = f"{base_url}/frames/{job_id}/logo.png"
```

Both `.gitignore` entries: `app/static/medias/`, `app/static/frames/`, `tmp/`, `output/`.

## Frame extraction (extractor.py)

Timestamp-based (`ffmpeg -ss <t> -i <video> -frames:v 1`), not `fps=1/interval`. This guarantees exactly N frames even for short videos.

`target_count = max(6, min(MAX_FRAMES, math.ceil(duration / FRAME_INTERVAL)))` — minimum 6 frames always.

Timestamps: `(i + 0.5) * duration / target_count` for each frame (centered in each slot, avoids intro/outro black frames).

## AI prompt gotchas (ai.py)

- The ANALYSIS_PROMPT uses `<<N>>` and `<<TITLE>>` tokens replaced via `.replace()`. **Never use `.format()`** — the prompt contains JSON examples with literal `{` `}` braces that cause `KeyError`.
- OpenRouter model IDs change over time. Check available vision models: `GET https://openrouter.ai/api/v1/models`, filter by `architecture.input_modalities` containing `"image"`.
- `analyze_frames` returns `suggested_frames` (top 5 ranked by score) plus `best_frame_*`. Fallback builds top 5 chronologically if ranking is absent.
- Images are sent as base64 data URLs to OpenRouter.

## Thumbnail templates (app/thumbnail_templates/)

Each folder contains:
- `meta.json`: `{ "id", "name", "description", "slots": [...], "tags": [...] }`
- `template.html`: Jinja2 with variables `{{ image_url }}`, `{{ title }}`, `{{ subtitle }}`, `{{ eyebrow }}`, `{{ accent_color }}`, `{{ logo_url }}`. CSS inline or `<style>`. Google Fonts via `@import`. Container: `.thumb-container` with `width:1280px; height:720px; overflow:hidden; position:relative`.

Playwright renders them at 1280×720 viewport, clips exactly, saves as JPEG.

## Route flow

| Method | Path | View | Purpose |
|---|---|---|---|
| `GET` | `/` | `index()` | Slim form: URL input → POST `/analyze` |
| `POST` | `/analyze` | `analyze()` | Validate (>180s, 16:9), download (cached), extract frames, AI analysis → returns `picker.html` (frame selection + customization) |
| `POST` | `/render` | `render_job()` | Render selected frame + customization → Playwright → `result.html` |
| `GET` | `/download/<job_id>/<template_id>` | `download()` | Serve generated JPG |
| `GET` | `/frames/<job_id>/<filename>` | `frames()` | Serve per-job temp files (logos) from `tmp/<job_id>/` |

Errors return `partials/error.html` (400 for validation, 404 for missing, 500 for runtime). The view catches exceptions and logs with `current_app.logger.exception()` — traceback appended to the partial when `app.debug` is true.

## Video validation (downloader.py)

- Duration strictly > 180 seconds. Error: `"Vídeo muito curto. Apenas vídeos com mais de 3 minutos são suportados."`
- Aspect ratio must be 16:9 horizontal. Tolerance: `abs(aspect - 16/9) < 0.05`. Uses `aspect_ratio` from yt-dlp JSON (fallback `width / height`).
- `download_video()` in `app/blueprints/thumbnail/thumbnail.py:analyze` stores the cache for frame extraction (timestamp-based, min 6 frames).

## Dev server & verification

```bash
flask run                        # dev server (port 5000)
# Verification without starting server:
python -c "from app import create_app; app = create_app(); client = app.test_client(); print(client.get('/').status_code)"
```

No `run.py` — entry point is `wsgi.py` (Gunicorn) or `flask run` (dev). Black is the formatter but may break due to `pathspec` / `typing_extensions` version conflicts in the venv.

## Docker

`docker compose up --build` — exposes port 8000 → 5000. Dockerfile installs ffmpeg and runs `playwright install --with-deps chromium` before switching to non-root user.
