# Then & Now: Glasgow through time

A full-screen map where you pick a street and drag a timeline (1840 to now) to see:
- **Then**: geotagged historic photos (Wikimedia Commons, openly licensed) and a historic Ordnance Survey map overlay for the era (National Library of Scotland via MapTiler).
- **Now**: street-level imagery of the same spot (Mapillary).

## Quick start
```bash
cp .env.example .env    # add MAPTILER_KEY (cloud.maptiler.com) and MAPILLARY_TOKEN (mapillary.com/dashboard/developers)
docker compose up -d --build
docker compose exec api python -m ingest curated_links
docker compose exec api python -m ingest wikimedia_commons
open http://localhost:5173
```
After you edit `.env`, restart the API: `docker compose up -d api`.

## Data sources & licensing
| Source | Used for | Rights |
|---|---|---|
| Wikimedia Commons ("Glasgow in the 1960s" and other decade categories, geotagged) | Historic photos | Open (CC/PD). Attribution shown |
| National Library of Scotland historic OS maps (MapTiler) | Map overlays 1885–1961 | CC BY 3.0. Free non-commercial tier |
| Mapillary | Today's street-level imagery | CC BY-SA 4.0 |
| OpenFreeMap / OpenStreetMap | Basemap | ODbL |
| glasgowthenandnow.com | Curated essays | Link only |
| Glasgow City Archives / Virtual Mitchell | Archive photo references | Link only. Ask archives@glasgowlife.org.uk to reuse images |

See `docs/sources/` for each source's assessment.
