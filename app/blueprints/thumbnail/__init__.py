from flask import Blueprint

from .thumbnail import analyze, download, frames, index, render_job

bp = Blueprint(
    "thumbnail",
    __name__,
    template_folder="templates",
    static_folder="static",
    url_prefix="/",
)

index.methods = ["GET"]
bp.add_url_rule("/", view_func=index)

analyze.methods = ["POST"]
bp.add_url_rule("/analyze", view_func=analyze)

render_job.methods = ["POST"]
bp.add_url_rule("/render", view_func=render_job)

download.methods = ["GET"]
bp.add_url_rule("/download/<job_id>/<template_id>", view_func=download)

frames.methods = ["GET"]
bp.add_url_rule("/frames/<job_id>/<filename>", view_func=frames)