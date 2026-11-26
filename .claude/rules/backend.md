---
paths:
  - "backend/**"
---
# Backend rules

- Python 3.12 + FastAPI. Type everything; request and response bodies are Pydantic models in `app/schemas.py`.
- Change the schema only through Alembic migrations in `backend/alembic/versions/`. Never call `create_all` in app code.
- Spatial queries use PostGIS (`ST_MakeEnvelope`, `ST_DWithin` on geography). SRID is always 4326.
- Tests must not touch the network. Use `httpx.MockTransport` and fixtures in `tests/fixtures/`. Pure-logic tests need no DB. DB-backed tests are marked `@pytest.mark.db`.
- Run tooling inside Docker: `docker compose run --rm api pytest -q`, `ruff check .`, `ruff format .`.
- Chat agent tests use a fake `StreamFn` (see `tests/test_chat.py`). Never call the live Anthropic API in tests.
