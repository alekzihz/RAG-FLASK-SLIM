# RAG Flask + Slim

Este repositorio contiene dos APIs que trabajan juntas para montar un flujo simple de búsqueda semántica sobre productos.

## Visión general

La arquitectura está dividida en dos partes:

- `api-ia-bd`: API PHP con Slim que orquesta el flujo, lee productos y llama a Flask.
- `api-embedding`: API Flask que construye el texto del producto, genera embeddings y compara preguntas contra el JSON local.

La idea es que PHP se encargue de la capa de negocio y de la fuente de productos, mientras que Python se encargue únicamente de los embeddings.

## Flujo general

### Indexación de productos

1. PHP toma los productos desde el mockup.
2. PHP envía cada producto a Flask.
3. Flask construye el documento del producto.
4. Flask genera el embedding.
5. Flask guarda el vector en `data/embeddings_productos.json`.

### Búsqueda

1. El usuario envía un mensaje de búsqueda a PHP.
2. PHP reenvía el mensaje a Flask.
3. Flask genera el embedding de la pregunta.
4. Flask compara contra los embeddings guardados.
5. Flask devuelve los `id` más similares.
6. PHP resuelve los productos finales y devuelve la respuesta.

## Proyectos

### `api-ia-bd`

API PHP con Slim. Sus responsabilidades son:

- cargar configuración desde `.env`
- tomar productos desde un mockup
- enviar el payload a Flask
- resolver productos por `id`

Documentación específica: [api-ia-bd/README.md](api-ia-bd/README.md)

### `api-embedding`

API Flask. Sus responsabilidades son:

- construir el documento del producto
- generar embeddings
- guardar y leer `embeddings_productos.json`
- comparar consultas con similitud coseno

Documentación específica: [api-embedding/README.md](api-embedding/README.md)

## Estructura del repositorio

- `api-ia-bd/`: proyecto PHP con Slim
- `api-embedding/`: proyecto Flask
- `planning.md`: notas y objetivo inicial de la arquitectura

## Contratos principales

### Flask

- `GET /health`
- `POST /embedding/producto`
- `POST /embedding/pregunta`

### PHP

- `GET /health`
- `POST /embedding/producto`
- `POST /embedding/pregunta`

## Notas

- No se usa base de datos vectorial en esta primera versión.
- El archivo JSON de embeddings vive en la capa de Flask.
- El cliente PHP no calcula embeddings.
