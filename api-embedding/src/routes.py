from __future__ import annotations

from flask import Blueprint, jsonify, request

from src.services.embedding_service import (
    build_product_document,
    handle_embedding_producto,
    handle_embedding_pregunta,
)

api_bp = Blueprint("api", __name__)


@api_bp.get("/health")
def healthcheck():
    return jsonify({"ok": True})


@api_bp.post("/embedding/producto")
def embedding_producto():
    payload = request.get_json(silent=True) or {}
    try:
        return jsonify(handle_embedding_producto(payload))
    except ValueError as error:
        return jsonify({"ok": False, "error": str(error)}), 400


@api_bp.post("/embedding/pregunta")
def embedding_pregunta():
    payload = request.get_json(silent=True) or {}
    return jsonify(handle_embedding_pregunta(payload))