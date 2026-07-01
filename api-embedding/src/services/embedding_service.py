from __future__ import annotations

import hashlib
import math
from typing import Any, Dict, List

from src import config
from src.services.embedding_store import load_embeddings, save_embeddings


def build_product_document(payload: Dict[str, Any]) -> str:
    parts = []

    product_id = payload.get("id")
    if product_id is not None:
        parts.append(f"ID: {product_id}")

    nombre = str(payload.get("nombre") or "").strip()
    if nombre:
        parts.append(f"Producto: {nombre}")

    categoria = str(payload.get("categoria") or "").strip()
    if categoria:
        parts.append(f"Categoría: {categoria}")

    descripcion = str(payload.get("descripcion") or "").strip()
    if descripcion:
        parts.append(f"Descripción: {descripcion}")

    return "\n".join(parts).strip()


def handle_embedding_producto(payload: Dict[str, Any]) -> Dict[str, Any]:
    product_id = payload.get("id")
    if product_id is None:
        raise ValueError("El campo 'id' es obligatorio")

    documento = build_product_document(payload)
    embedding = generate_embedding(documento)

    record = {
        "id": product_id,
        "documento": documento,
        "embedding": embedding,
    }
    entries = load_embeddings(config.EMBEDDINGS_FILE)
    entries = [entry for entry in entries if entry.get("id") != record["id"]]
    entries.append(record)
    save_embeddings(config.EMBEDDINGS_FILE, entries)
    return {"ok": True, "id": product_id, "documento": documento}


def handle_embedding_pregunta(payload: Dict[str, Any]) -> List[Dict[str, Any]]:
    mensaje = str(payload.get("mensaje") or "").strip()
    if not mensaje:
        return []

    pregunta_embedding = generate_embedding(mensaje)
    entries = load_embeddings(config.EMBEDDINGS_FILE)
    ranked = []

    for entry in entries:
        stored_embedding = entry.get("embedding", [])
        if not isinstance(stored_embedding, list):
            continue
        score = cosine_similarity(pregunta_embedding, stored_embedding)
        ranked.append({"id": entry.get("id"), "score": round(score, 4)})

    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked[:3]


def generate_embedding(texto: str, dimensions: int = 8) -> List[float]:
    digest = hashlib.sha256(texto.encode("utf-8")).digest()
    vector = []

    for index in range(dimensions):
        start = index * 4
        chunk = digest[start : start + 4]
        if len(chunk) < 4:
            chunk = (chunk + digest)[:4]
        value = int.from_bytes(chunk, byteorder="big", signed=False)
        normalized = (value / 0xFFFFFFFF) * 2.0 - 1.0
        vector.append(round(normalized, 6))

    return vector


def cosine_similarity(left: List[float], right: List[float]) -> float:
    if not left or not right:
        return 0.0

    length = min(len(left), len(right))
    left_slice = left[:length]
    right_slice = right[:length]
    dot_product = sum(first * second for first, second in zip(left_slice, right_slice))
    left_norm = math.sqrt(sum(value * value for value in left_slice))
    right_norm = math.sqrt(sum(value * value for value in right_slice))

    if left_norm == 0.0 or right_norm == 0.0:
        return 0.0

    return dot_product / (left_norm * right_norm)