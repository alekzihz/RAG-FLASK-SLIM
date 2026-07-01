# api-embedding

Esqueleto mínimo de una API Flask para embeddings.

Objetivo del módulo:

- Recibir documentos de productos.
- Recibir `id`, nombre de producto, categoría y descripción.
- Generar y persistir embeddings en `data/embeddings_productos.json`.
- Comparar una pregunta contra los embeddings guardados.

No se instala nada en esta fase. Solo se deja la estructura de Flask, los endpoints y el almacenamiento local listos para pruebas muy simples.

## Estructura

- `app.py`: fábrica Flask y registro de rutas.
- `src/config.py`: rutas compartidas y ubicación del JSON.
- `src/routes.py`: endpoints HTTP.
- `src/services/embedding_service.py`: lógica de embeddings y búsqueda.
- `src/services/embedding_store.py`: lectura y escritura del JSON.
- `wsgi.py`: punto de arranque WSGI.
- `tests/test_smoke.py`: comprobación mínima de los contratos.
- `data/embeddings_productos.json`: almacén inicial vacío.

## Contrato de producto

`POST /embedding/producto` recibe como mínimo:

```json
{
  "id": 15,
  "nombre": "Taladro Bosch",
  "categoria": "Herramientas",
  "descripcion": "Taladro percutor inalámbrico"
}
```

Flask construye el documento con esos campos, genera el embedding y guarda el resultado en el JSON. El cliente no envía embeddings.
