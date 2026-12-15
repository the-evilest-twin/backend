# Backend

A small FastAPI service built with Python 3.14 and packaged with `uv`.

## Local development

Requires Python 3.14 and [`uv`](https://docs.astral.sh/uv/).

```powershell
uv sync
uv run uvicorn backend.main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive documentation is
served at `/docs` and `/redoc`.

## Endpoints

- `GET /` - Returns an example tutorial link.
- `GET /items/{item_id}` - Returns the item ID and optional `q` query parameter.

Example:

```text
GET http://127.0.0.1:8000/items/123?q=test
```

## Docker

Build and run the service with:

```powershell
docker build -t backend .
docker run --rm -p 8000:8000 -e PORT=8000 backend
```