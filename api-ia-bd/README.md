# api-ia-bd

API PHP con Slim que actúa como capa de orquestación entre la fuente de productos y la API Flask de embeddings.

## Propósito

Este proyecto no genera embeddings ni hace la búsqueda semántica por su cuenta.

Su trabajo es:

- leer configuración desde `.env`
- tomar productos desde un mockup
- enviar el payload a Flask
- recibir los resultados de búsqueda de Flask
- resolver los productos finales por `id`

## Variables de entorno

Crear un archivo `.env` en la raíz con estas claves:

```env
DB_USER=
DB_PASSWORD=
PYTHON_API_URL=http://127.0.0.1:5000
```

`DB_USER` y `DB_PASSWORD` quedan preparados para cuando conectes una base real.
`PYTHON_API_URL` apunta a la API Flask.

## Estructura

- `composer.json`: dependencias fijas y autoload PSR-4.
- `.env`: configuración local.
- `public/index.php`: punto de entrada HTTP.
- `src/bootstrap.php`: carga manual del `.env` y wiring inicial.
- `src/Controller/SearchController.php`: orquestación del flujo.
- `src/Service/EmbeddingClient.php`: cliente HTTP hacia Flask.
- `src/Repository/ProductoMockup.php`: catálogo mockup de productos.
- `tests/SmokeTest.php`: comprobación mínima del flujo.

## Instalación básica

```bash
cd /home/alexis/github/rag/api-ia-bd
composer install
```

Si todavía no quieres instalar nada, al menos deja el `.env` creado para documentar la configuración.

## Ejecución

Con Slim instalado y el servidor PHP disponible:

```bash
php -S localhost:8000 -t public
```

## Flujo

### `POST /embedding/producto`

Este endpoint no recibe parámetros en el cuerpo.

PHP toma todos los productos desde `ProductoMockup`, construye el payload por cada uno y llama a Flask con `storeProductEmbedding`.

La respuesta devuelve cuántos productos se indexaron y el resultado de cada llamada.

### `POST /embedding/pregunta`

Recibe un cuerpo con el mensaje de búsqueda.

PHP manda el mensaje a Flask, recibe los `id` más similares y luego resuelve los productos en el mockup.

## Endpoints

### `GET /health`

Respuesta:

```json
{ "ok": true }
```

### `POST /embedding/producto`

No requiere body.

Respuesta de ejemplo:

```json
{
  "ok": true,
  "total": 2,
  "results": [
    { "ok": true, "id": 15, "documento": "..." },
    { "ok": true, "id": 27, "documento": "..." }
  ]
}
```

### `POST /embedding/pregunta`

Ejemplo:

```json
{
  "mensaje": "Busco un taladro para hormigón"
}
```

## Notas

- El cliente hacia Flask está en `src/Service/EmbeddingClient.php`.
- El mockup de productos está en `src/Repository/ProductoMockup.php`.
- La carga del `.env` se hace manualmente en `src/bootstrap.php` para mantener el esqueleto simple.
