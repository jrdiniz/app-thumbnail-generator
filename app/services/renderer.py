import json
import os
import tempfile

from flask import current_app
from jinja2 import Environment, FileSystemLoader, select_autoescape
from playwright.sync_api import sync_playwright


def _templates_dir() -> str:
    return current_app.config["THUMBNAIL_TEMPLATES_DIR"]


def list_templates() -> list[dict]:
    root = _templates_dir()
    templates = []
    if not os.path.isdir(root):
        return templates

    for name in sorted(os.listdir(root)):
        meta_path = os.path.join(root, name, "meta.json")
        tmpl_path = os.path.join(root, name, "template.html")
        if not (os.path.isfile(meta_path) and os.path.isfile(tmpl_path)):
            continue
        with open(meta_path, encoding="utf-8") as f:
            meta = json.load(f)
        meta["id"] = meta.get("id", name)
        meta["dir"] = name
        templates.append(meta)
    return templates


def _get_template_dir(template_id: str) -> str:
    root = _templates_dir()
    candidate = os.path.join(root, template_id)
    if os.path.isdir(candidate):
        return candidate
    for name in os.listdir(root):
        meta_path = os.path.join(root, name, "meta.json")
        if os.path.isfile(meta_path):
            with open(meta_path, encoding="utf-8") as f:
                if json.load(f).get("id") == template_id:
                    return os.path.join(root, name)
    raise ValueError(f"Template de thumbnail não encontrado: {template_id}")


def render_thumbnail(template_id: str, context: dict, output_path: str) -> str:
    template_dir = _get_template_dir(template_id)

    env = Environment(
        loader=FileSystemLoader(template_dir),
        autoescape=select_autoescape(),
    )
    template = env.get_template("template.html")
    html = template.render(**context)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    html_file = tempfile.NamedTemporaryFile(
        mode="w", suffix=".html", delete=False, encoding="utf-8"
    )
    html_file.write(html)
    html_file.close()

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1280, "height": 720})
            page.goto(f"file://{html_file.name}", wait_until="networkidle")
            page.screenshot(
                path=output_path,
                clip={"x": 0, "y": 0, "width": 1280, "height": 720},
                type="jpeg",
            )
            browser.close()
    finally:
        if os.path.exists(html_file.name):
            os.remove(html_file.name)

    return os.path.abspath(output_path)


def render_all_templates(
    context: dict, output_dir: str, template_ids: list[str] = None
) -> list[dict]:
    os.makedirs(output_dir, exist_ok=True)
    results = []
    templates_meta = {t["id"]: t for t in list_templates()}

    if template_ids is None:
        template_ids = list(templates_meta.keys())

    for template_id in template_ids:
        meta = templates_meta.get(template_id)
        if meta is None:
            continue
        output_path = os.path.join(output_dir, f"{template_id}.jpg")
        render_thumbnail(template_id, context, output_path)
        results.append(
            {
                "template_id": template_id,
                "template_name": meta.get("name", template_id),
                "output_path": output_path,
                "output_filename": os.path.basename(output_path),
            }
        )
    return results