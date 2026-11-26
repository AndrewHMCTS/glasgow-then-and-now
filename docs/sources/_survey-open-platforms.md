# Survey: open-licence image platforms and aggregators (Glasgow, pre-2000)

Surveyed on 2026-11-25. Counts are the values the live APIs returned unless they are marked as estimates. Each source is detailed in its own file in this folder.

| Rank | Source | Est. Glasgow pre-2000 items | Date range | Licence | Rights value | Needs key? | Geodata quality | Recommendation |
|---|---|---|---|---|---|---|---|---|
| 1 | [Geograph](geograph.md) | ~300–500 (NS56: 54 in the 1970s and 168 in 1980–94, verified) | 1950s–1994, a few earlier | CC BY-SA 2.0 | open | Yes (free; worked keyless in tests) | Excellent: exact lat/long, 1 km grid ref, direction in the detail API | NEEDS KEY FROM USER |
| 2 | [Rijksmuseum](rijksmuseum.md) | 117 (`title=Glasgow&type=foto`, verified) | 1868–c.1913 | PDM / CC0 | open | No | Poor: city only, but street names are in the titles, so geocode | INGEST NOW |
| 3 | [Flickr](flickr.md) (CC/PD + The Commons) | Not countable without a key. Estimate several hundred to ~2,000. Commons "glasgow" tag: 105 | 1890s–1999 | Per photo. Licences 4, 5, 7–12 are open. NC/ND are link_only | open / link_only | Yes (`FLICKR_KEY`) | Good for member photos (lat/long + accuracy). Commons is 13% geotagged | NEEDS KEY FROM USER |
| 4 | [Europeana](europeana.md) | 934 (image, 1800–1999, has coords, verified). ~200–400 useful after dedupe | 1860s–1990s, mostly pre-1920 | Per item (PDM, CC0, CC BY seen) | open per item | Yes (free account and key; `api2demo` for tests) | Poor: place centroids only, so geocode | NEEDS KEY FROM USER |
| 5 | [Library of Congress Photochrom](library-of-congress.md) | Est. 15–30 (unverified: loc.gov returned 403 to our fetcher) | c.1890–1900 | "No known restrictions on publication" | open (per item check) | No | Poor: title and subject only, so geocode | INGEST NOW (after the user confirms loc.gov is reachable) |
| 6 | [Wellcome Collection](wellcome-collection.md) | 362 images match "glasgow"; ~20–50 relevant (est.) | 19th c.–1910s | PDM / CC BY 4.0 | open | No | None | SKIP (reach it via Europeana) |
| 7 | [Smithsonian](smithsonian.md) | 99 ("Glasgow" AND "Scotland"); <10 photos | 1880s | CC0 | open | Yes (api.data.gov; DEMO_KEY) | City centroid | SKIP (hand-curate 2–5) |
| 8 | [Wikidata](wikidata.md) | 2,525 items with P18 within 10 km, but only 1 dated P18 (2019). ~0 historic | n/a | CC0 data; images via Commons | n/a | No | Excellent (P625), but the images are modern | SKIP as images; use as a geocoding gazetteer |
| 9 | [Internet Archive](internet-archive.md) | 685 (mostly maps) / 42 titled, mostly ship records | 1800s–1990s | Mostly none stated | link_only | No | None | SKIP |
| 10 | [Openverse](openverse.md) | 240 (capped) | unknown | Per item CC | n/a | No | None, no taken date | SKIP (use Flickr) |
| 11 | [Historypin](historypin.md) | Unknown: API returns 404 | n/a | Per pin, often all rights reserved | link_only | Was HMAC key | n/a | SKIP / LINK-ONLY |
| 12 | [The Met](met-museum.md) | Unknown: API returns 410 Gone | n/a | CC0 | open (moot) | No | None | SKIP |

## Notes
- **Overlap.** Many Geograph images are already on Commons, so de-duplicate on the Geograph photo ID. Rijksmuseum, British Library/Flickr and Wellcome items reappear inside Europeana, so exclude those `DATA_PROVIDER`s from Europeana once the direct connectors exist.
- **Pre-1950 gap.** Rijksmuseum (Annan, 1868–77), the LoC photochroms (c.1890–1900) and Europeana (BL illustrations, Zurich 1899, Wellcome 1910) are the open pre-1950 sources. All of them need **title-based geocoding**, which is a prerequisite feature. Use Wikidata P625 for streets and buildings as the gazetteer.
- **Keys to request from the user** (to go in `.env`; Claude must not edit it): `GEOGRAPH_KEY`, `FLICKR_KEY`, `EUROPEANA_KEY`.
