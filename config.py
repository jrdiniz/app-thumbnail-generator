import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config(object):
    # Default
    SECRET_KEY = os.getenv("SECRET_KEY")

    # YouTube Thumbnail Generator
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "google/gemini-2.5-flash")
    FRAME_INTERVAL = int(os.getenv("FRAME_INTERVAL", 30))
    MAX_FRAMES = int(os.getenv("MAX_FRAMES", 20))
    CLEANUP_DELAY = int(os.getenv("CLEANUP_DELAY", 600))

    MEDIAS_DIR = os.path.join(BASE_DIR, "app", "static", "medias")
    FRAMES_DIR = os.path.join(BASE_DIR, "app", "static", "frames")
    TMP_DIR = os.path.join(BASE_DIR, "tmp")
    OUTPUT_DIR = os.path.join(BASE_DIR, "output")
    THUMBNAIL_TEMPLATES_DIR = os.path.join(
        BASE_DIR, "app", "thumbnail_templates"
    )

    # Extensions and Blueprints to load
    EXTENSIONS = [
        # "app.extensions.configurations"  # Loaded explicitly in factory
    ]

    BLUEPRINTS = [
        "app.blueprints.thumbnail"
    ]


class ProductionConfig(Config):
    # Debug
    DEBUG = False


class DevelopmentConfig(Config):
    # Debug
    DEBUG = True