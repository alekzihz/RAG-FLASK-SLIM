# api-embedding

API Flask encargada de construir documentos de producto, generar embeddings y mantener un JSON local como almacén de vectores.

## Propósito

Este proyecto recibe el producto ya preparado desde PHP, arma el texto final, genera el embedding y lo guarda en `data/embeddings_productos.json`.

También recibe una pregunta, genera su embedding y compara contra los embeddings guardados para devolver los productos más cercanos.

## Requisitos

- Python 3.10 o superior
- Entorno virtual recomendado
- Flask
- `sentence-transformers` si quieres sustituir el embedding determinista del esqueleto por un modelo real

## Estructura

- `app.py`: fábrica Flask y registro de rutas.
- `src/config.py`: rutas compartidas y ubicación del JSON.
- `src/routes.py`: endpoints HTTP.
- `src/services/embedding_service.py`: lógica de documento, embedding y similitud.
- `src/services/embedding_store.py`: lectura y escritura del JSON.
- `wsgi.py`: punto de arranque WSGI.
- `tests/test_smoke.py`: comprobación mínima de los contratos.
- `data/embeddings_productos.json`: almacén inicial vacío.

## Instalación básica

```bash
cd /home/alexis/github/rag/api-embedding
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install Flask
```

Si quieres usar un modelo real para embeddings:

```bash
pip install sentence-transformers torch
```

## Ejecución

Con el entorno virtual activo:

```bash
flask --app app run --debug
```

O directamente:

```bash
python app.py
```

## Endpoints

### `GET /health`

Respuesta:

```json
{ "ok": true }
```

### `POST /embedding/producto`

Recibe un producto con estos campos mínimos:

```json
{
  "id": 15,
  "nombre": "Taladro Bosch GSB 18V",
  "categoria": "Herramientas",
  "descripcion": "Taladro percutor inalámbrico para hormigón"
}
```

Flask construye el documento, genera el embedding y lo guarda en el JSON.

Respuesta de ejemplo:

```json
{
  "ok": true,
  "id": 15,
  "documento": "ID: 15\nProducto: Taladro Bosch GSB 18V\nCategoría: Herramientas\nDescripción: Taladro percutor inalámbrico para hormigón"
}
```

### `POST /embedding/pregunta`

Recibe la consulta de búsqueda:

```json
{
  "mensaje": "Busco un taladro para hormigón"
}
```

Respuesta de ejemplo:

```json
[
  { "id": 15, "score": 0.93 },
  { "id": 27, "score": 0.88 }
]
```

## Notas

- El esqueleto usa un embedding determinista local para no depender de instalar un modelo durante la fase inicial.
- El cliente PHP no envía embeddings.
- El archivo `data/embeddings_productos.json` se crea automáticamente al arrancar la app.
