# YouTube Thumbnail Generator

Gere thumbnails 1280×720 para vídeos do YouTube a partir do próprio conteúdo: baixa o vídeo com **yt-dlp**, extrai frames com **ffmpeg**, escolhe o melhor frame com **IA (OpenRouter/Gemini)** e renderiza thumbnails em HTML com **Playwright**.

> **Nota para agentes de IA**: Consulte `AGENTS.md` para convenções detalhadas de código, arquitetura e regras mandatórias do projeto.

## Stack

| Componente | Tecnologia |
|---|---|
| Microframework | Flask (Python 3.12) — factory pattern + Blueprints |
| Interface (UI) | Bootstrap 5, Bootstrap Icons |
| Interatividade | HTMX |
| Frontend deps | npm — `app/static/package.json` |
| Download de vídeo | yt-dlp |
| Extração de frames | ffmpeg (subprocess) |
| Renderização | Playwright (HTML → imagem 1280×720) |
| IA | OpenRouter API (`google/gemini-2.5-flash`) |
| WSGI server | Gunicorn |
| Containerização | Docker |

## Pré-requisitos

- Python 3.12+
- **ffmpeg** instalado no sistema (`apt install ffmpeg` / `brew install ffmpeg`)
- Node.js (para instalar as deps frontend via npm)
- Conta no [OpenRouter](https://openrouter.ai) com uma API key

## Setup

```bash
# 1. Virtualenv (Python 3.12)
python3.12 -m venv env
source env/bin/activate

# 2. Dependências Python (Flask, yt-dlp, playwright, requests...)
pip install -r requirements.txt

# 3. Instalar Chromium para o Playwright
playwright install chromium

# 4. Dependências frontend (Bootstrap, Bootstrap Icons, HTMX)
cd app/static && npm install && cd ../..

# 5. Configurar .env
cp .env.example .env   # edite OPENROUTER_API_KEY

# 6. Executar
flask run
```

A aplicação fica disponível em `http://localhost:5000`.

## Como usar

1. Acesse a página inicial
2. Cole a **URL do YouTube**
3. (Opcional) Preencha título, subtítulo, eyebrow, cor de destaque e logo
   - Se deixar os campos de texto vazios, a IA sugere título e eyebrow
4. Selecione 1+ **templates** de thumbnail
5. Clique em **Gerar Thumbnails** (aguarde — processamento síncrono de 60 a 120s)
6. Veja o melhor frame escolhido pela IA, as thumbnails geradas e baixe as imagens

## Variáveis de ambiente (.env)

| Variável | Descrição | Default |
|---|---|---|
| `FLASK_APP` | Pacote da aplicação | `app` |
| `FLASK_DEBUG` | Modo debug | `True`/`False` |
| `FLASK_CONFIG_FILE` | Classe de configuração | `config.DevelopmentConfig` |
| `SECRET_KEY` | Chave secreta do Flask | — |
| `OPENROUTER_API_KEY` | Chave da API OpenRouter | — |
| `OPENROUTER_MODEL` | Modelo com visão | `google/gemini-2.5-flash` |
| `FRAME_INTERVAL` | Segundos entre frames | `30` |
| `MAX_FRAMES` | Limite de frames enviados à IA | `20` |
| `CLEANUP_DELAY` | Segundos para limpar tmp do job | `600` |

## Estrutura do projeto

```
.
├── app/
│   ├── __init__.py                 # Factory: create_app()
│   ├── extensions/                 # Extensões Flask
│   │   └── configurations.py       # init_app(app) — dotenv + config class
│   ├── blueprints/
│   │   └── thumbnail/              # Blueprint principal (gerador de thumbnails)
│   │       ├── __init__.py         # Objeto `bp` + URL rules
│   │       ├── thumbnail.py        # View functions
│   │       ├── AGENTS.md
│   │       └── templates/
│   │           ├── index.html
│   │           └── partials/{result,error}.html
│   ├── services/                   # Lógica de domínio
│   │   ├── downloader.py           # yt-dlp: download + metadados
│   │   ├── extractor.py            # ffmpeg: extração de frames
│   │   ├── ai.py                   # OpenRouter: análise de frames
│   │   └── renderer.py             # Playwright: renderiza templates
│   ├── thumbnail_templates/        # Templates HTML das thumbnails (16:9)
│   │   ├── dark_bold_v1/
│   │   ├── dark_bold_v2/
│   │   ├── minimal_v1/
│   │   └── gradient_v1/
│   ├── static/                     # Assets (npm)
│   │   ├── package.json
│   │   └── css/custom.css
│   └── templates/
│       └── base.html               # Template base (Bootstrap 5 + HTMX)
├── config.py                       # Classes Config (EXTENSIONS, BLUEPRINTS)
├── wsgi.py                         # Entry point WSGI
├── requirements.txt
├── Dockerfile / compose.yaml
└── tmp/ , output/                  # gitignored — vídeos, frames e thumbnails
```

## Criando novos templates de thumbnail

Cada template de thumbnail é uma pasta em `app/thumbnail_templates/`:

```
app/thumbnail_templates/meu_template/
├── template.html    # HTML 1280×720, container .thumb-container
└── meta.json         # Metadados (id, name, description, slots, tags)
```

Variáveis Jinja2 disponíveis no `template.html`:

| Variável | Descrição |
|---|---|
| `image_url` | URL HTTP do frame escolhido |
| `title` | Título (formulário ou sugestão da IA) |
| `subtitle` | Subtítulo (opcional) |
| `eyebrow` | Texto curto acima do título (opcional) |
| `accent_color` | Hex, ex: `#FAFF00` |
| `logo_url` | URL do logo enviado (vazio se ausente) |

Regras:

1. Container raiz: `<div class="thumb-container">` com `width:1280px; height:720px; overflow:hidden; position:relative`
2. Use Google Fonts via `@import` para tipografia
3. Imagem de fundo com `object-fit: cover`
4. CSS inline ou em `<style>` no próprio arquivo (sem dependências externas além das fonts)

## Deploy

### Docker (desenvolvimento)

```bash
docker compose up --build
```

A aplicação fica disponível em `http://localhost:8000`.

### Ansible (produção)

Credenciais são gerenciadas com `ansible-vault`:

```bash
ansible-vault encrypt_string --name 'openrouter_api_key' '<valor>'
ansible-playbook -i hosts deploy.yml --ask-vault-pass
```

Em produção use `gunicorn --timeout 300` (o processamento síncrono pode demorar).

## Comandos comuns

| Comando | Descrição |
|---|---|
| `flask run` | Servidor de desenvolvimento |
| `flask run --debug` | Hot reload |
| `playwright install chromium` | Instala Chromium para o Playwright |
| `npm install` | Instalar deps frontend (em `app/static/`) |
| `black .` | Formatar código Python |
| `docker compose up --build` | Build e executa container |