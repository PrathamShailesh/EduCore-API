# EduCore API

EduCore is a FastAPI service for academic sessions and asynchronous, simulated AI evaluations. It uses a layered architecture: routers validate HTTP input, services own business rules, repositories isolate persistence, and Redis provides caching and the RQ job queue.

## Run with Docker

Copy `.env.example` to `.env`, set a strong `JWT_SECRET`, then run:

```bash
docker compose up --build
```

The API is available at `http://localhost:8000`; interactive documentation is at `/docs`.

## Local development

Install Python 3.12 dependencies with `pip install -e '.[dev]'`. Start PostgreSQL and Redis, configure `.env`, run `alembic upgrade head`, then start the API with `uvicorn app.main:app --reload`. Start the worker separately with `rq worker evaluations --url $REDIS_URL`.

## Environment

`DATABASE_URL`, `REDIS_URL`, `JWT_SECRET`, `JWT_ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`, and `SESSION_CACHE_TTL_SECONDS` are configured through the environment. See `.env.example` for defaults.

## Example

```bash
curl -X POST http://localhost:8000/auth/register -H 'content-type: application/json' -d '{"name":"Ada","email":"ada@example.com","password":"strong-password","role":"teacher"}'
curl -X POST http://localhost:8000/auth/login -H 'content-type: application/json' -d '{"email":"ada@example.com","password":"strong-password"}'
```

Use the returned bearer token on `POST /sessions`; then trigger an evaluation with `POST /evaluations/{session_id}/trigger`.

## Tests and quality

Run `pytest`, `ruff check .`, and `black --check .`. CI runs these checks on every push and pull request.

## Suggested commit history

1. `chore: initialize FastAPI service and quality tooling`
2. `infra: add PostgreSQL, Redis, Docker Compose, and Alembic`
3. `feat: add JWT authentication and user registration`
4. `feat: enforce reusable role-based authorization`
5. `feat: implement session CRUD service`
6. `feat: cache session listings in Redis`
7. `feat: enqueue and process evaluation jobs with RQ`
8. `test: cover authentication, RBAC, sessions, and queue trigger`
9. `ci: add GitHub Actions quality gate`
10. `docs: document architecture and engineering decisions`
