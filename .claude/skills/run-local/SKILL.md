---
name: run-local
description: Start the Then & Now app locally in Docker, apply migrations, ingest data and open the map. Use when asked to run, start, demo or screenshot the app.
---
# Run locally

```bash
cp -n .env.example .env              # then the user fills in MAPTILER_KEY and MAPILLARY_TOKEN
docker compose up -d --build         # db :5432, api :8000, web :5173
docker compose run --rm api alembic upgrade head
docker compose run --rm api python -m ingest curated_links
docker compose run --rm api python -m ingest wikimedia_commons   # takes a few minutes; polite rate limit
curl -s http://localhost:8000/api/health
open http://localhost:5173
```

- Logs: `docker compose logs -f api` or `docker compose logs -f web`.
- Reset the DB: `docker compose down -v`.
- Without `MAPTILER_KEY` the historic overlays are hidden. Without `MAPILLARY_TOKEN` the "Now" panel shows a link to Mapillary and OpenStreetMap instead.
