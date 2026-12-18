# Backend

Backend system for the EngD AI bootcamp

## Local development

Requires Python 3.14 and [`uv`](https://docs.astral.sh/uv/).

```powershell
uv sync
uv run uvicorn backend.main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive documentation is
served at `/docs` and `/redoc`.

## Endpoints

The live version of the API swagger UI should be available at `https://backend-rrs9.onrender.com/docs`.

## Docker

Build and run the service with:

Alternatively, you can run the API locally if you have docker installed by running the following command in the root directory:

```
docker compose up
```
