# Historypin

## Summary
Historypin is a crowd-sourced map of historic photos with date and location, and it would be ideal in principle. However, the documented public API v7 (https://historypin.github.io/api-docs) **returned HTTP 404** for every pattern we tried, including the pattern from the docs. Licences are per pin and often "Copyright (c) all rights reserved". The site itself is live ("All rights reserved © 2010 - 2026 Shift Design, Inc.").

## Licence
Per pin. The API docs list `license:` search values including "Public Domain", "CC-BY" and "Copyright (c) all rights reserved". The terms page (https://www.historypin.org/en/terms-and-conditions/) returned 404 to our fetcher, so we could not confirm the site-level reuse terms.

## Rights value
`link_only`, because the API is unavailable and the terms are unverified.

## Access
The documented gallery endpoint is `https://www.historypin.org/en/api/{project-path}/pin/get_gallery.json?bounds=lat_lo,lng_lo,lat_hi,lng_hi&date=year_min:year_max&search=keyword:...,license:...&limit=N`. The docs describe HMAC-signed requests with an API key. Verified 404s:
- `/en/api/pin/get_gallery.json?search=keyword:glasgow&limit=3`
- `/en/api/explore/pin/get_gallery.json?search=glasgow&limit=3`
- `/en/api/first-world-war-centenary/pin/get_gallery.json?bounds=55.80,-4.40,55.92,-4.10&limit=3`
- `/en/api/` (the docs index)

## Geodata
Per the docs: the map endpoint returns `[id, lat, lng]` triples. Gallery results have no explicit place field.

## Dates
Per the docs: `date` as free text (e.g. "12 September 1960"), and a `date=year_min:year_max` filter.

## Coverage
Unknown. The API was unreachable and HTML scraping is not appropriate.

## Recommendation
**SKIP** for automated ingestion. If wanted, contact Historypin for API access or a data export, and add notable Glasgow collections to `curated_links.yaml` as `link_only`. Do not scrape.
