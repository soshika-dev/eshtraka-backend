"""Application factory and entrypoint."""

from __future__ import annotations

import uuid
from flask import Flask, g, jsonify, request
from flask_cors import CORS
from flask_smorest import Api

from app.config import get_settings, Settings, configure_logging, Container
from app.interfaces.api import auth_bp, catalog_bp, cart_bp, checkout_bp, orders_bp
from app.interfaces.middleware.auth_guard import require_auth


def create_app() -> Flask:
    settings = get_settings()
    configure_logging(settings)
    container = Container(settings)

    app = Flask(__name__)
    app.config["API_TITLE"] = "E-Commerce API"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.1.0"
    app.config["OPENAPI_URL_PREFIX"] = "/"
    app.config["OPENAPI_SWAGGER_UI_PATH"] = "/docs"
    app.config["OPENAPI_SWAGGER_UI_VERSION"] = "5.11.4"
    app.config["OPENAPI_REDOC_PATH"] = "/redoc"
    app.config["OPENAPI_REDOC_VERSION"] = "next"
    app.config["container"] = container

    CORS(app, resources={r"*": {"origins": settings.allowed_origins}})

    api = Api(app)
    api.register_blueprint(auth_bp)
    api.register_blueprint(catalog_bp)
    api.register_blueprint(cart_bp)
    api.register_blueprint(checkout_bp)
    api.register_blueprint(orders_bp)

    # Health endpoint
    @app.get("/health")
    def health():  # type: ignore[no-untyped-def]
        return jsonify({"status": "ok"})

    # Request ID middleware
    @app.before_request
    def assign_request_id():  # type: ignore[no-untyped-def]
        g.request_id = str(uuid.uuid4())

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host=get_settings().app_host, port=get_settings().app_port, debug=get_settings().app_debug)
