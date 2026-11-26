# Historypin

Assessed 2026-11-25. This was an assessment only. No API calls were made.

## Summary
Historypin is a user-generated map of historic photos ("pin old photographs and associated stories onto Google Maps"). Its Wikipedia article reports over 200,000 assets, with the UK and the USA the heaviest contributors. Each pin has a location, a date and a contributor-chosen licence, which is the right shape for this app. The service is still online, but its API documentation is undated, and we found no Glasgow-specific collection.

## Licence
- Licences are chosen per item. The API's search syntax accepts licence filters including "Public Domain", "Open Government Licence", several Creative Commons variants, "No known copyright restrictions" and "Copyright (c) all rights reserved" (https://historypin.github.io/api-docs).
- Metadata: Historypin announced it would adopt "CC0 licensing of metadata", in line with Europeana (https://leuven2012.europeana.eu/post/historypin-joins-europeana-in-adoption-of-cc0-licensing-of-metad, dated c.2012).
- We couldn't fetch Historypin's own terms and conditions page (404 at the URLs we tried), so its current terms are **unverified**.
- robots.txt (https://www.historypin.org/robots.txt) carries content signals `search=yes, ai-train=no`. It blocks named AI crawlers, allows Googlebot and Bingbot, and **ends with a catch-all `User-agent: *` / `Disallow: /`**. It reserves rights under Article 4 of the EU DSM Directive 2019/790. Generic clients should treat the site as closed to crawling.

## Rights value
- Pins with a licence of Public Domain, CC0, CC BY or CC BY-SA, after provenance review (the same licence-laundering risk as Flickr groups): `open`.
- Everything else: `link_only`.

## Access
- API v7 (https://historypin.github.io/api-docs), at `https://www.historypin.org/en/api/`. Map endpoint: `/{project-path}/pin/get_map.json?date=YYYY:YYYY`, returning `[id, lat, lng]` arrays (https://historypin.github.io/api-docs/items/map/index.html). The authentication page in the docs returns 404. Rate limits are undocumented.
- We didn't test whether the API is still live, because the robots catch-all suggests asking first.
- HTML scraping is not permitted (robots.txt).

## Geodata
Every pin has latitude and longitude, placed by the contributor. Some pins also have a Street View pose (heading and pitch). The API docs don't say whether this is exposed.

## Dates
Contributor-entered dates of varying precision (exact date, year, or a range). The API filters by `year_min:year_max`.

## Coverage
Unknown for Glasgow. The UK is a major contributor overall, but we found no Glasgow channel or project. Likely tens to low hundreds of pins. Not counted.

## Recommendation
**(b) for now. (a) if Historypin confirms API access.** Email Historypin (contact on historypin.org) to ask whether API v7 is still supported for third-party read access, what the rate limits are, and what terms apply. If they confirm, a small connector filtered to the Glasgow area and to open licences could produce `open` records with good coordinates. Until then, add hand-picked pins as curated link-only entries. Priority: medium-low.
