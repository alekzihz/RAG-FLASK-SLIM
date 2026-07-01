from pathlib import Path
import unittest

from app import create_app
from src import config
from src.services.embedding_service import build_product_document, handle_embedding_producto
from src.services.embedding_store import load_embeddings, save_embeddings



class SmokeTest(unittest.TestCase):
    def test_healthcheck(self) -> None:
        app = create_app()
        client = app.test_client()
        response = client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"ok": True})

    def test_document_builder(self) -> None:
        document = build_product_document(
            {
                "id": 15,
                "nombre": "Taladro Bosch",
                "categoria": "Herramientas",
                "descripcion": "Taladro percutor inalámbrico",
            }
        )
        self.assertIn("ID: 15", document)
        self.assertIn("Taladro Bosch", document)
        self.assertIn("Categoría: Herramientas", document)

    def test_embedding_producto_builds_document_and_embedding(self) -> None:
        temp_path = Path(__file__).resolve().parent / "_tmp_embeddings.json"
        original_file = config.EMBEDDINGS_FILE
        try:
            config.EMBEDDINGS_FILE = temp_path
            response = handle_embedding_producto(
                {
                    "id": 15,
                    "nombre": "Taladro Bosch",
                    "categoria": "Herramientas",
                    "descripcion": "Taladro percutor inalámbrico",
                }
            )
            self.assertEqual(response["ok"], True)
            self.assertEqual(response["id"], 15)
            self.assertIn("documento", response)
            stored = load_embeddings(temp_path)
            self.assertEqual(len(stored), 1)
            self.assertEqual(stored[0]["id"], 15)
            self.assertIn("documento", stored[0])
            self.assertIn("embedding", stored[0])
        finally:
            config.EMBEDDINGS_FILE = original_file
            if temp_path.exists():
                temp_path.unlink()

    def test_json_store_roundtrip(self) -> None:
        temp_path = Path(__file__).resolve().parent / "_tmp_embeddings.json"
        try:
            save_embeddings(temp_path, [{"id": 1, "embedding": [0.1]}])
            self.assertEqual(load_embeddings(temp_path), [{"id": 1, "embedding": [0.1]}])
        finally:
            if temp_path.exists():
                temp_path.unlink()


if __name__ == "__main__":
    unittest.main()