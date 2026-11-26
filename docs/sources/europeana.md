# Europeana

## Summary
Europeana is a European aggregator with an explicit per-item `rights` URI and a `reusability=open` filter. For Glasgow it contains mostly 19th- and early-20th-century material: British Library book illustrations (also on Flickr Commons), Rijksmuseum photos (Annan), Zurich Central Library prints (1899) and Wellcome images (1910). Coordinates, where present, are place centroids (Glasgow, Scotland or UK), not photo locations.

## Licence
Per item, in `rights[]`, e.g. `http://creativecommons.org/publicdomain/mark/1.0/`, `http://creativecommons.org/publicdomain/zero/1.0/` or `http://creativecommons.org/licenses/by/4.0/` (verified). The Search API docs (https://europeana.atlassian.net/wiki/spaces/EF/pages/2385739812/Search+API+Documentation) say `reusability` filters by copyright status with values "open, restricted or permission". API terms: https://europeana.eu/en/rights/terms-of-use.

## Rights value
`open` only when `rights[0]` is PDM, CC0, CC BY or CC BY-SA. Anything else is `link_only`. Attribution: `<dcCreator> / <dataProvider> via Europeana, <licence>`.

## Access
- **Endpoint (verified):** `https://api.europeana.eu/record/v2/search.json?query=glasgow&reusability=open&qf=TYPE:IMAGE&qf=YEAR:[1800 TO 1999]&qf=pl_wgs84_pos_lat:*&rows=100&profile=standard&cursor=*`, with header `X-Api-Key: {EUROPEANA_KEY}` (the `wskey=` parameter is deprecated).
- The brackets must be URL-encoded (`YEAR%3A%5B1800%20TO%201999%5D`), otherwise you get HTTP 400.
- **Key.** Our tests used the public demo key `api2demo`. Production needs a free personal key, which requires a Europeana account (https://www.europeana.eu/how-to-register-for-and-manage-an-api-key). Each user gets one personal key.
- **Limits.** Europeana notes that personal-key rate limits were "progressively reduced until April 2026", and the current figure is not published in the pages we found. Use `cursor` for deep paging.

## Geodata
`edmPlaceLatitude` and `edmPlaceLongitude` are string arrays. Values seen: `55.86111,-4.25` (Glasgow centroid), `57.0,-5.0` (Scotland) and `54.6,-2.0` (UK). These are useless for street-level plotting, so geocode from `title`/`dcDescription`. No bearing.

## Dates
`year` is an array of strings (e.g. `["1877","1868"]`). `edmTimespanLabel` is multilingual (e.g. "1894", "19th century"). Precision is year or century. Take `min(year)`.

## Coverage
Live `totalResults`:
- `query=glasgow&reusability=open`, any type, with coordinates: **3,168**
- `+TYPE:IMAGE +YEAR:[1800 TO 1999]`: **1,100**
- `+TYPE:IMAGE +YEAR:[1800 TO 1999] +pl_wgs84_pos_lat:*`: **934**

Many of these are book illustrations, non-Glasgow items (e.g. "Glasgow" as a ship's home port), or duplicates of Rijksmuseum and BL/Flickr material. **Estimate:** about 200–400 genuinely useful Glasgow street and building images.

Example (trimmed, verified):
```json
{"id":"/2059209/5515_11229821914_50dccc9436_o_jpg",
 "title":["Glasgow Green from \"Glasgow Public Parks, etc\"."],
 "year":["1894"],"edmPlaceLatitude":["55.86111","54.6"],"edmPlaceLongitude":["-4.25","-2.0"],
 "rights":["http://creativecommons.org/publicdomain/mark/1.0/"],
 "dataProvider":["The British Library"],
 "edmIsShownBy":["https://farm6.staticflickr.com/5515/11229821914_50dccc9436_o.jpg"],
 "guid":"https://www.europeana.eu/item/2059209/5515_11229821914_50dccc9436_o_jpg"}
```

## Recommendation
**NEEDS KEY FROM USER** (free Europeana account and key, `EUROPEANA_KEY`). Second wave: ingest only after Rijksmuseum. Exclude `DATA_PROVIDER` Rijksmuseum to avoid duplicates, and require geocoding before items appear on the map.
