# AGENTS.md — Flask Boilerplate

## Stack

| Componente | Tecnologia |
|---|---|
| Microframework | Flask (Python 3.12) |
| Interface (UI) | Bootstrap 5, Bootstrap Icons |
| Interatividade | HTMX (obrigatório em toda interface) |
| Frontend deps | npm — `app/static/package.json` |
| WSGI server | Gunicorn |
| Containerização | Docker (Dockerfile + compose.yaml) |
| Deploy | Ansible + ansible-vault (credenciais criptografadas) |
| Configuração | python-dotenv + classes Python |

## Regras mandatórias

1. **Bootstrap 5 e Bootstrap Icons** — Todo componente de interface deve utilizar o framework Bootstrap 5 e Bootstrap Icons. Nunca usar CSS customizado se o Bootstrap já oferece o componente equivalente.
2. **HTMX obrigatório** — Toda interatividade em interfaces (formulários, navegação parcial, atualizações dinâmicas) deve ser implementada com HTMX. Não utilizar JavaScript vanilla ou outros frameworks JS.
3. **Sem Flask-WTF** — Formulários devem ser criados com HTML puro + HTMX, nunca com Flask-WTF.
4. **npm local** — Todas as dependências JavaScript e extensões frontend devem ser instaladas localmente via npm no diretório `app/static/`. O controle de dependências está em `app/static/package.json`.
5. **Deploy com Ansible + ansible-vault** — O deploy da aplicação utiliza Ansible (`deploy.yml`) e credenciais são gerenciadas com `ansible-vault`.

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
# 5. Configurar .env (ver seção Variáveis de Ambiente)
# 6. Executar
flask run
```

## Variáveis de ambiente (.env)

| Variável | Descrição | Valores |
|---|---|---|
| `FLASK_APP` | Pacote da aplicação | `app` |
| `FLASK_DEBUG` | Modo debug | `True` ou `False` |
| `FLASK_CONFIG_FILE` | Classe de configuração | `config.DevelopmentConfig` ou `config.ProductionConfig` |
| `SECRET_KEY` | Chave secreta do Flask | String aleatória |

Exemplo desenvolvimento:
```
FLASK_APP=app
FLASK_DEBUG=True
FLASK_CONFIG_FILE=config.DevelopmentConfig
SECRET_KEY=<chave-secreta>
```

## Arquitetura

### Factory Pattern com carregamento dinâmico

A aplicação utiliza o padrão factory (`app/__init__.py:create_app()`). Blueprints e extensões são carregados dinamicamente a partir das listas em `config.py`, usando `importlib.import_module()`.

```
app/
├── __init__.py              # create_app() — factory
├── extensions/              # Extensões Flask (carregadas dinamicamente)
│   └── configurations.py    # init_app(app) — dotenv + config class
├── blueprints/              # Blueprints (carregados dinamicamente)
│   ├── webui/               # Blueprint de interface web
│   │   ├── AGENTS.md        # Documentação do blueprint
│   │   ├── __init__.py      # Objeto `bp` (Blueprint)
│   │   ├── webui.py         # View functions
│   │   └── templates/       # Templates do blueprint
│   └── models.py            # Placeholder para modelos SQLAlchemy
├── static/
│   ├── package.json         # Dependências npm
│   └── node_modules/        # Pacotes instalados (gitignored)
└── templates/
    └── base.html            # Template base (Bootstrap 5 + HTMX)
```

### Contrato de Blueprint

Todo blueprint deve expor um objeto `bp` do tipo `Blueprint` em seu `__init__.py`:

```python
# app/blueprints/novo_modulo/__init__.py
from flask import Blueprint
from .views import minha_view

bp = Blueprint("novo_modulo", __name__, template_folder="templates")
minha_view.methods = ["GET"]
bp.add_url_rule("/rota", view_func=minha_view)
```

Registre o blueprint em `config.py`:
```python
BLUEPRINTS = [
    "app.blueprints.webui",
    "app.blueprints.novo_modulo",
]
```

### Contrato de Extensão

Toda extensão deve expor uma função `init_app(app)`:

```python
# app/extensions/minha_extensao.py
def init_app(app):
    # Inicializar extensão
    pass
```

Registre a extensão em `config.py`:
```python
EXTENSIONS = [
    "app.extensions.minha_extensao",
]
```

## Frontend

### Dependências

O arquivo `app/static/package.json` gerencia as dependências frontend. Pacotes atuais:
- **bootstrap** `^5.3.8`
- **bootstrap-icons** `^1.13.1`
- **htmx.org** `^2.0.10`

O template base (`app/templates/base.html`) já inclui Bootstrap CSS/JS, Bootstrap Icons e HTMX a partir do `node_modules` local.

Para adicionar uma nova biblioteca:
```bash
cd app/static && npm install <pacote> && cd ../..
```

### Convenções de template

- Todos os templates herdam de `base.html` (`{% extends "base.html" %}`)
- Componentes de UI devem usar classes Bootstrap 5
- Ícones devem usar Bootstrap Icons (`<i class="bi bi-..."></i>`)
- Interatividade deve usar atributos HTMX (`hx-get`, `hx-post`, `hx-target`, etc.)

## Deploy

### Docker (desenvolvimento)
```bash
docker compose up --build
```

### Ansible (produção)
```bash
ansible-playbook -i hosts deploy.yml --ask-vault-pass
```

Credenciais de produção (SECRET_KEY, senhas de banco, chaves de API) devem ser armazenadas criptografadas com `ansible-vault`:
```bash
ansible-vault encrypt_string --name 'secret_key' '<valor>'
```

## Comandos comuns

| Comando | Descrição |
|---|---|
| `flask run` | Executa servidor de desenvolvimento |
| `flask run --debug` | Executa com hot reload |
| `npm install` | Instala dependências frontend (em `app/static/`) |
| `npx npm-check-updates -u` | Atualiza versões no `package.json` |
| `black .` | Formata código Python |
| `docker compose up --build` | Build e executa container Docker |
| `ansible-playbook -i hosts deploy.yml --ask-vault-pass` | Deploy em produção |

## Convenções de código

- **Formatter**: Black (configurado no VS Code — `.vscode/settings.json`)
- **Python**: Seguir PEP 8, sem comentários desnecessários
- **Templates**: Herdar de `base.html`, usar Bootstrap 5 + HTMX
- **Organização**: Um blueprint por diretório em `app/blueprints/`
- **Views**: Funções de rota em `<blueprint>/<blueprint>.py`, registro de URL rules em `<blueprint>/__init__.py`
