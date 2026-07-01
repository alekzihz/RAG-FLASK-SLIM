# api-ia-bd

Esqueleto mínimo de una API PHP con Slim.

Este arranque no instala dependencias ni conecta MySQL. Solo deja la estructura de Slim, las capas de aplicación y los puntos de integración preparados para pruebas muy simples.

## Variables de entorno

Crear un archivo `.env` en la raíz con estas claves:

- `DB_USER`
- `DB_PASSWORD`
- `PYTHON_API_URL`

La API PHP usa `PYTHON_API_URL` para llamar a Flask.

## Estructura

- `composer.json`: dependencias y autoload PSR-4 de Slim.
- `public/index.php`: punto de entrada HTTP.
- `src/bootstrap.php`: wiring mínimo de dependencias.
- `src/Controller/SearchController.php`: orquestación de búsqueda.
- `src/Service/EmbeddingClient.php`: cliente hacia la API de embeddings.
- `src/Repository/ProductoMockup.php`: mockup de productos.
- `tests/SmokeTest.php`: comprobación mínima del flujo.

## Flujo

`POST /embedding/producto` recibe un `id` de producto. PHP busca el producto en el mockup, construye el cuerpo y lo manda al endpoint de Flask.

`POST /embedding/pregunta` recibe el mensaje de búsqueda, lo envía a Flask y luego resuelve los productos por los `id` devueltos.
