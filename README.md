# Todo App Backend

REST API for managing tasks and categories.

**Stack:** Python 3.12, FastAPI, SQLAlchemy 2, PostgreSQL, Alembic, Pydantic, pytest, Docker.

## Architecture

```
router (app/api) → service (app/services) → repository (app/repositories) → ORM (app/models)
```

- `schemas`: Pydantic request/response schemas (with validation)
- `services`: business logic and transaction management
- `repositories`: database access
- `migrations`: schema migrations (Alembic)

## Run with Docker (one command)

```bash
cp .env.example .env      # then change POSTGRES_PASSWORD (and the same password in DATABASE_URL)
docker compose up --build
```

Migrations are applied automatically on startup. API: http://127.0.0.1:8080, Swagger docs: http://127.0.0.1:8080/docs

## Run locally (API without Docker)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
docker compose up -d db   # database only
alembic upgrade head
uvicorn app.main:app --reload --port 8080
```

## Tests

```bash
pytest
```

Tests use an in-memory SQLite database, so PostgreSQL is not required.

## Endpoints

| Method | URL                | Description       |
|--------|--------------------|-------------------|
| GET    | `/tasks`           | List tasks        |
| POST   | `/tasks`           | Create a task     |
| PATCH  | `/tasks/{id}`      | Update a task     |
| DELETE | `/tasks/{id}`      | Delete a task     |
| GET    | `/categories`      | List categories   |
| POST   | `/categories`      | Create a category |
| PATCH  | `/categories/{id}` | Update a category |
| DELETE | `/categories/{id}` | Delete a category |

## Migrations

```bash
alembic revision --autogenerate -m "description"   # create a migration after changing models
alembic upgrade head                               # apply migrations
```