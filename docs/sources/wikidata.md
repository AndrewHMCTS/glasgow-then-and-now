# Wikidata

## Summary
Wikidata has many Glasgow streets and buildings with `P625` coordinates and a `P18` image. Those images are Commons files and are overwhelmingly **modern** photos. Wikidata has no general "historic image" property, and date qualifiers on P18 are almost never used. Wikidata is therefore **not** a useful source of historic photos. Its value is as a **gazetteer** for geocoding street and building names from Rijksmuseum, Europeana and LoC titles.

## Licence
Data is CC0 (https://www.wikidata.org/wiki/Wikidata:Licensing). The P18 images are Commons files with per-file licences, already covered by our Commons connector.

## Rights value
Not applicable for images (they would come through Commons). Gazetteer data is CC0.

## Access
- **SPARQL (verified):** `https://query.wikidata.org/sparql?format=json&query=<urlencoded>`.
- No key is needed.
- Limits: the WDQS policy is 60 s of query time per minute per client, and a descriptive User-Agent is expected. Use the generic UA.
- Bulk dumps: https://dumps.wikimedia.org/wikidatawiki/entities/.

## Geodata
`P625` as WKT, e.g. `"Point(-4.208 55.8472)"` (longitude first).

## Dates
`P18` can carry a `P585` (point in time) qualifier, but this is almost unused.

## Coverage
Verified counts:
- Items within 10 km of George Square with `P18`: **2,525**.
- Items in the same radius whose `P18` has a `P585` date qualifier: **1**. That one is "2019 European Athletics Indoor Championships", image Emirates Arena, 2019-03-01.

**Historic pre-2000 images: about 0** that Commons does not already provide.

## Recommendation
**SKIP** as an image source. Use it as a **geocoding helper** when we geocode titles: the SPARQL `wikibase:around` query plus label match on streets and buildings (e.g. `wdt:P31 wd:Q79007` for street).
