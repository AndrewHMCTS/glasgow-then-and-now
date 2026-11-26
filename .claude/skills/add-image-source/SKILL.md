---
name: add-image-source
description: Checklist for adding a new historic photo source (e.g. Flickr Commons, Geograph, Canmore) to the ingestion pipeline. Use when the user asks to pull images from a new website or archive.
---
# Add an image source

1. **Assess first.** Run the `source-researcher` agent, which writes `docs/sources/<slug>.md`. Stop here if the terms forbid reuse and linking.
2. **Pick `rights`.** Use `open` only with an explicit open licence (PD, CC0, CC-BY, CC-BY-SA, or Flickr "no known copyright restrictions"). Everything else is `link_only`.
3. **Write the connector.** Create `backend/ingest/sources/<slug>.py` subclassing `Source`, and register it in `backend/ingest/sources/__init__.py` (`SOURCES`).
4. **Add fixtures and tests.** Save a trimmed real response to `backend/tests/fixtures/<slug>_*.json`, then write `backend/tests/test_<slug>.py` with a MockTransport.
5. **Add attribution.** Make sure `attribution` and `licence` are filled for every record. Add the source name to the frontend attribution list in `frontend/src/lib/attribution.ts`.
6. **Run it.** `docker compose run --rm api python -m ingest <slug>`, then check `/api/photos`.
7. **Verify.** Run `docker compose run --rm api pytest -q` and `ruff check .`.
