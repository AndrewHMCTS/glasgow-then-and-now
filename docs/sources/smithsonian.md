# Smithsonian Open Access

## Summary
The Smithsonian has CC0 metadata and images, but almost no Glasgow photographs. The few 1880s NMAH photos found ("Glasgow Cathedral", "George Square, Glasgow") are the only relevant hits, among many objects that were merely made in Glasgow (mugs, spoons, posters).

## Licence
Per item: `content.descriptiveNonRepeating.metadata_usage.access` = `"CC0"` (verified). See https://www.si.edu/openaccess.

## Rights value
`open` where `access == "CC0"`. Attribution: `<unit>, Smithsonian Institution, CC0`.

## Access
- **Endpoint (verified):** `https://api.si.edu/openaccess/api/v1.0/search?q=<query>&rows=N&api_key={SI_KEY}`
- An api.data.gov key is required. `DEMO_KEY` works for tests but is heavily rate-limited. Standard api.data.gov keys allow 1,000 requests per hour.

## Geodata
`content.indexedStructured.geoLocation` gives a city-level centroid (`55.833333/-4.25`) plus a place hierarchy ("United Kingdom, Scotland, Glasgow City"). Geocode from the title.

## Dates
`content.indexedStructured.date` as decades (e.g. `"1880s"`).

## Coverage
Live `rowCount`:
- `glasgow AND online_media_type:Images`: **1,018**, mostly people named Glasgow.
- `"Glasgow" AND "Scotland" AND online_media_type:Images`: **99**. Of the first 10, 2 are photographs (Glasgow Cathedral, 1880s; George Square, Glasgow, 1880s).

**Estimate: under 10 relevant photos.**

## Recommendation
**SKIP** for a connector. Optionally hand-curate the 2–5 relevant CC0 photos later.
