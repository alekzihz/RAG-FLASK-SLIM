from __future__ import annotations

from flask import Flask

from src.config import DATA_DIR, EMBEDDINGS_FILE
from src.routes import api_bp


def create_app() -> Flask:
    app = Flask(__name__)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    EMBEDDINGS_FILE.touch(exist_ok=True)
    app.register_blueprint(api_bp)
    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)