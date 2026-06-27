# Flask Boilerplate

Boilerplate para aplicações Flask com Bootstrap 5, Bootstrap Icons, HTMX e deploy via Ansible.

> **Nota para agentes de IA**: Consulte `AGENTS.md` para convenções detalhadas de código, arquitetura e regras mandatórias do projeto.

## Stack

| Componente | Tecnologia |
|---|---|
| Microframework | Flask (Python 3.12) |
| Interface (UI) | Bootstrap 5, Bootstrap Icons |
| Interatividade | HTMX |
| Frontend deps | npm — `app/static/package.json` |
| WSGI server | Gunicorn |
| Containerização | Docker |
| Deploy | Ansible + ansible-vault |

## Regras mandatórias

1. **Bootstrap 5 e Bootstrap Icons** — Todo componente de interface deve utilizar o framework. Nunca usar CSS customizado se o Bootstrap já oferece o componente equivalente.
2. **HTMX obrigatório** — Toda interatividade deve ser implementada com HTMX. Não utilizar JavaScript vanilla ou outros frameworks JS.
3. **Sem Flask-WTF** — Formulários devem ser criados com HTML puro + HTMX.
4. **npm local** — Dependências JavaScript instaladas via npm em `app/static/`.
5. **Deploy com Ansible + ansible-vault** — Credenciais gerenciadas com `ansible-vault`.

## Setup rápido

```bash
# 1. Clone
git clone git@github.com:jrdiniz/flask-boilerplate.git .

# 2. Virtualenv (Python 3.12)
python3.12 -m venv env
source env/bin/activate

# 3. Dependências Python
pip install -r requirements.txt

# 4. Dependências frontend
cd app/static && npm install && cd ../..

# 5. Configurar .env
cp .env.example .env   # ou crie manualmente (veja abaixo)

# 6. Executar
flask run
```

## Variáveis de ambiente (.env)

Crie um arquivo `.env` na raiz do projeto:

**Desenvolvimento:**
```
FLASK_APP=app
FLASK_DEBUG=True
FLASK_CONFIG_FILE=config.DevelopmentConfig
SECRET_KEY=<sua-chave-secreta>
```

**Produção:**
```
FLASK_APP=app
FLASK_DEBUG=False
FLASK_CONFIG_FILE=config.ProductionConfig
SECRET_KEY=<sua-chave-secreta>
```

## Estrutura do projeto

```
.
├── app/                       # Código fonte da aplicação
│   ├── __init__.py            # Factory: create_app()
│   ├── extensions/            # Extensões Flask (carregamento dinâmico)
│   │   └── configurations.py  # init_app(app) — dotenv + config class
│   ├── blueprints/            # Blueprints (carregamento dinâmico)
│   │   ├── webui/             # Blueprint de interface web
│   │   │   ├── AGENTS.md      # Documentação do blueprint
│   │   │   ├── __init__.py    # Objeto bp (Blueprint) + URL rules
│   │   │   ├── webui.py       # View functions
│   │   │   └── templates/     # Templates do blueprint
│   │   └── models.py          # Placeholder para modelos SQLAlchemy
│   ├── static/                # Assets frontend (npm)
│   │   ├── package.json       # Dependências npm
│   │   └── node_modules/      # Pacotes instalados (gitignored)
│   └── templates/
│       └── base.html          # Template base (Bootstrap 5 + HTMX)
├── config.py                  # Classes de configuração
├── wsgi.py                    # Entry point WSGI
├── requirements.txt           # Dependências Python
├── Dockerfile                 # Imagem Docker
├── compose.yaml               # Docker Compose
├── deploy.yml                 # Playbook Ansible
├── gunicorn.conf.py.j2        # Template Gunicorn (Ansible)
├── AGENTS.md                  # Convenções para agentes de IA
└── README.md                  # Este arquivo
```

## Adicionando novos módulos

O boilerplate utiliza carregamento dinâmico via `config.py`. Para detalhes completos, consulte `AGENTS.md`.

### Novo Blueprint

1. Crie o módulo expondo o objeto `bp` (Blueprint)
2. Registre em `config.py`:

```python
BLUEPRINTS = [
    "app.blueprints.webui",
    "app.blueprints.novo_modulo",
]
```

### Nova Extensão

1. Crie o módulo expondo a função `init_app(app)`
2. Registre em `config.py`:

```python
EXTENSIONS = [
    "app.extensions.minha_extensao",
]
```

## Frontend

Dependências gerenciadas via npm em `app/static/package.json`:

| Pacote | Versão |
|---|---|
| bootstrap | ^5.3.8 |
| bootstrap-icons | ^1.13.1 |
| htmx.org | ^2.0.10 |

O template base (`app/templates/base.html`) já inclui Bootstrap CSS/JS, Bootstrap Icons e HTMX do `node_modules` local.

### Adicionar nova biblioteca

```bash
cd app/static && npm install <pacote> && cd ../..
```

### Atualizar pacotes

```bash
npx npm-check-updates -u
npm install
```

## Deploy

### Docker (desenvolvimento)

```bash
docker compose up --build
```

A aplicação fica disponível em `http://localhost:8000`.

### Ansible (produção)

Credenciais são gerenciadas com `ansible-vault`:

```bash
# Criptografar credenciais
ansible-vault encrypt_string --name 'secret_key' '<valor>'

# Executar deploy
ansible-playbook -i hosts deploy.yml --ask-vault-pass
```

## Comandos comuns

| Comando | Descrição |
|---|---|
| `flask run` | Servidor de desenvolvimento |
| `flask run --debug` | Hot reload |
| `npm install` | Instalar deps frontend (em `app/static/`) |
| `black .` | Formatar código Python |
| `docker compose up --build` | Build e executa container |
| `ansible-playbook -i hosts deploy.yml --ask-vault-pass` | Deploy em produção |
