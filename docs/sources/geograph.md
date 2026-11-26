# Geograph Britain & Ireland

## Summary
Crowd-sourced, grid-square-indexed photos of Britain. All images are CC BY-SA 2.0 and have precise lat/long. Most photos are recent, but contributors have uploaded hundreds of scanned 1950s–1990s Glasgow photos, and the search engine can filter by year taken. Many Geograph images are already mirrored on Wikimedia Commons, so we must de-duplicate on the Geograph photo ID. This is the best-value open source of precisely geolocated 1960s–1990s Glasgow photos.

## Licence
- Every item in the syndicator response carries `"licence":"http://creativecommons.org/licenses/by-sa/2.0/"` (verified live, see example below).
- From https://www.geograph.org.uk/help/api, users must show the photographer's credit, state that the image is Creative Commons licensed, and license adaptations under CC (ShareAlike). The page also asks that you "ideally link back to the original photo page".
- Hotlinking is not addressed on the API page. The reuse page (`/reuse.php`) returned HTTP 403 to our fetcher. The page also says not to embed a personal API key in public web projects.

## Rights value
`open`. Attribution: `© <author>, CC BY-SA 2.0, https://www.geograph.org.uk/photo/<id>`.

## Access
- **Endpoint (verified):** `https://api.geograph.org.uk/syndicator.php?key={GEOGRAPH_KEY}&text=<query>&format=JSON&perpage=100&page=N`
- **Key.** The docs say "you will need a unique API key". Our test requests without `key=` still returned data, but that should not be relied on. A free key is available from the Geograph site.
- **Other endpoints** (from /help/api): `api/photo/{id}/{key}` (photo details), `export.csv.php?key=...` (capped at 1,000 rows), and bulk MySQL dumps at https://data.geograph.org.uk/dumps (the recommended route for large pulls).
- **Limits.** No numeric rate limit is published. The docs say most searches reach only the first 1,000 matches, and the live API is "not for bulk collection". Use about 1 request per second.
- **robots.txt** (https://www.geograph.org.uk/robots.txt): "Bulk scraping of Geograph pages is strictly prohibited". It disallows `/search.php`, `/browse.php`, `/gridref/` and `/export.` for `*`, and fully blocks ClaudeBot, GPTBot and others. Use only the API host with a key. Never scrape HTML pages.
- **Query syntax (verified).** `text=hectad:NS56 year:1975` and OR lists such as `year:(1970 | 1971 | ...)` work. `decade:1980s` returned HTTP 400 on the syndicator, even though the Browser help page documents it. Other fields: `gridref:NS5865`, `hectad:NS56`, `myriad:NS`, `day:YYYYMMDD`, `month:YYYYMM` (help: https://www.geograph.org.uk/help/search_new and https://www.geograph.org.uk/article/Keyword-Searching-in-the-Browser).

## Geodata
Exact `lat`/`long` per item, as decimal strings (e.g. `"lat":"55.852281","long":"-4.293861"`). The title is prefixed with the 1 km grid ref (`NS5664 : ...`). Camera direction is a search field (`direction:180`) and is available from the photo detail API. It is not in the syndicator feed.

## Dates
`imageTaken` is `YYYY-MM-DD` when known. It is **absent** for items whose taken date is year-only or month-only, as seen in several 1975 and 1977–78 items. Query one year at a time (`year:1975`), so the year is known from the query even when `imageTaken` is missing. `date` is the submission time (Unix epoch). Do not use it.

## Coverage
Live counts from the feed `description`:
- `hectad:NS56 year:(1970..1979 OR-list)`: "(54 in total)"
- `hectad:NS56 year:(1980..1994 OR-list)`: "(168 in total)"
- `hectad:NS56 year:1975`: "(5 in total)"
- `hectad:NS66 year:1985`: 0
- `q=NS5665` (any date, within 10 km): "50,372 images"

**Estimate:** about 250–350 pre-1995 photos in NS56 (central and west Glasgow), plus perhaps 100–200 in NS57, NS66 and NS67. That gives roughly **300–500 Glasgow items dated before 1995**, mostly 1960s–1990s with a few earlier. Some of these are already in our Commons ingest.

Example item (trimmed, verified):
```json
{"title":"NS5664 : Before demolition","link":"https://www.geograph.org.uk/photo/111934",
 "author":"James Allan","guid":"111934","imageTaken":"1975-12-25",
 "lat":"55.852281","long":"-4.293861",
 "thumb":"https://s2.geograph.org.uk/photos/11/19/111934_d1131eb9_120x120.jpg",
 "licence":"http://creativecommons.org/licenses/by-sa/2.0/"}
```

## Recommendation
**NEEDS KEY FROM USER** (free Geograph API key; the user should add it to `.env` as e.g. `GEOGRAPH_KEY`). Build the connector to loop over hectads `NS56, NS57, NS66, NS67` (optionally `NS46, NS47`) and over years 1850–1994, one year per request:
`https://api.geograph.org.uk/syndicator.php?key={GEOGRAPH_KEY}&text=hectad:NS56+year:1975&format=JSON&perpage=100`
Skip any ID already present in the Commons ingest. If we ever need more than a few thousand records, use the dumps instead.
