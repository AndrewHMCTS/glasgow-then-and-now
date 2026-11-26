# CLAUDE.md

Then & Now is a single-page, FlightRadar24-style map. You pick a street, city and year, and see historic photos and a historic OS map overlay for that period, alongside street-level imagery of today. Glasgow comes first. An in-app Claude chat ("Ask the map") answers questions from the archive and can move the map.

## Stack
- `frontend/`: React 19 + TypeScript + Vite 6 + MapLibre GL 5. Basemap from OpenFreeMap (positron).
- `backend/`: Python 3.12 + FastAPI + SQLAlchemy 2/GeoAlchemy2 + Alembic. Ingestion CLI in `backend/ingest/`.
- `db`: PostgreSQL 16 + PostGIS 3.4.
- Everything runs in `docker compose`: db :5432, api :8000, web :5173 (Vite proxies `/api` to the API).

## Commands
```bash
docker compose up -d --build                                   # api runs `alembic upgrade head` on start
docker compose exec api python -m ingest curated_links
docker compose exec api python -m ingest wikimedia_commons [--decades 1950,1960] [--max-per-decade 300]
docker compose exec api pytest -q                              # includes DB tests (DATABASE_URL is set in the container)
docker compose exec api sh -c "ruff format . && ruff check . && mypy app ingest --ignore-missing-imports"
cd frontend && npm test && npm run lint && npm run build
```
Local Python is 3.9, so always run backend tooling inside the container.

## Where things live
- API routes: `backend/app/routes/` (photos, layers + basemaps, geocode, now, chat, health). Shared photo queries: `app/queries.py`. Cached Nominatim: `app/services/geocode.py`. Schemas: `app/schemas.py`. Models: `app/models.py`.
- Migrations: `backend/alembic/versions/`. Change the schema only through a migration.
- Sources: `backend/ingest/sources/`, registered in `SOURCES`. Shared helpers in `ingest/base.py` (`PhotoRecord`, `upsert`, `http_client`, `get_with_retry`). Dates go through `ingest/date_parse.py`. `wikimedia_commons_located` adds pre-1950, un-geotagged Glasgow files (decade/19th-century categories, Thomas Annan) located via SDC P1259/P625 (`exact`), depicted P180 item (`depicted`) or a Nominatim-geocoded street name (`street`), stored in `photos.location_precision`.
- Config data: `backend/data/map_layers.yaml` (historic overlays and modern basemaps) and `backend/data/curated_links.yaml` (link-only references).
- Frontend: components in `frontend/src/components/`, pure logic plus vitest tests in `frontend/src/lib/`, API calls in `frontend/src/api/client.ts`.
- Source assessments: `docs/sources/*.md`.

## Chat agent
- `POST /api/chat` streams server-sent events (`meta`, `text`, `action`, `error`, `done`). `GET /api/chat/status` reports whether it is configured.
- `backend/app/agent/`: `prompt.py` (static system prompt, cached), `tools.py` (data tools that query PostGIS, and map tools that become browser actions; every input is validated with Pydantic), `loop.py` (Messages API tool loop, streaming), `store.py` (in-memory conversations and rate limit; nothing persisted).
- Model `CHAT_MODEL` (default `claude-haiku-5-5`), key `ANTHROPIC_API_KEY`. Without a key, chat shows as off.
- Frontend: `components/ChatPanel.tsx`; `lib/mapActions.ts` validates actions before they change app state; `lib/sse.ts` parses the stream. Claude cites photos as `[[photo:ID]]`, which render as cards with attribution.
- Claude only gets the user's text, the map state and tool results. Never send IPs or other user details to it.

## Licensing (non-negotiable; see .claude/rules/licensing.md)
- `rights=open` means the image may be shown, always with licence and attribution. `rights=link_only` means metadata and an outbound link only. This is enforced in `PhotoRecord`, the API serializer and a DB check constraint.
- glasgowthenandnow.com, Glasgow City Archives (Virtual Mitchell) and TheGlasgowStory are **link_only**.
- Respect robots.txt and rate limits. Use the generic User-Agent. Never send user personal details to external services.

## Secrets
`.env` (gitignored) holds `MAPTILER_KEY` (NLS historic layers), `MAPILLARY_TOKEN` and `ANTHROPIC_API_KEY` (chat). Claude must not read or write `.env`. A hook and the deny rules enforce this, so ask the user to edit it. Template: `.env.example`.

## Claude setup
- Agents: `source-researcher` (assess a new source), `ingestion-engineer` (build a connector), `map-ui-reviewer` (review frontend).
- Skills: `run-local`, `add-image-source`, `add-map-layer`.
- Hooks: format on edit (ruff/prettier when available), block `.env` writes, and a test reminder on stop.
