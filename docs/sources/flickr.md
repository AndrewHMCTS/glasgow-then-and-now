# Flickr (The Commons + CC-licensed member photos)

## Summary
Flickr has two relevant pools. The first is **The Commons**: institutional uploads marked "No known copyright restrictions". It is small for Glasgow, and much of it is British Library book illustrations. The second is **member photos under CC/PD licences**. Many members have scanned family and enthusiast photos of 1950s–1990s Glasgow, and many are geotagged. `flickr.photos.search` supports bbox + licence + taken-date + has_geo filters. An API key is mandatory, so we could not run a live count.

## Licence
Licence is per photo, as IDs from `flickr.photos.licenses.getInfo` (https://www.flickr.com/services/api/flickr.photos.licenses.getInfo.html):
0 All Rights Reserved; 1 CC BY-NC-SA 2.0; 2 CC BY-NC 2.0; 3 CC BY-NC-ND 2.0; **4 CC BY 2.0; 5 CC BY-SA 2.0**; 6 CC BY-ND 2.0; **7 No known copyright restrictions; 8 United States Government Work; 9 CC0; 10 Public Domain Mark; 11 CC BY 4.0; 12 CC BY-SA 4.0**; 13 CC BY-ND 4.0; 14 CC BY-NC 4.0; 15 CC BY-NC-SA 4.0; 16 CC BY-NC-ND 4.0.

API terms (https://www.flickr.com/services/api/tos/): do not "Cache or store any Flickr user photos other than for reasonable periods". Applications must show "This product uses the Flickr API but is not endorsed or certified by SmugMug, Inc." You may not show more than 30 Flickr user photos per page. The Commons rights statement is at https://www.flickr.com/commons/usage/.

## Rights value
- `open` for licences **4, 5, 7, 8, 9, 10, 11, 12**. Attribution: `<owner_name> / Flickr, <licence>`, plus a link to the photo page.
- `link_only` for NC and ND licences (1, 2, 3, 6, 13–16). These are conservative choices: ND restricts adaptation and NC restricts use.
- Never ingest licence 0.
- Images should be loaded live from Flickr's static URLs (with attribution), not stored long-term, to stay within the "reasonable periods" caching clause.

## Access
- **Endpoint:** `https://api.flickr.com/services/rest/?method=flickr.photos.search&api_key={FLICKR_KEY}&...&format=json&nojsoncallback=1`
- **Key (verified).** Required. A call without a key returned `{"stat":"fail","code":100,"message":"Invalid API Key (Key has invalid format)"}`. The key is requested through the Flickr app-creation page and tied to a Flickr account. https://www.flickr.com/services/developer/api/ says "make sure you don't apply for the key under a developer's personal account". No OAuth is needed for search.
- **Rate limit.** "If your application stays under 3600 queries per hour across the whole key" (https://www.flickr.com/services/developer/api/).
- **Search limits** (https://www.flickr.com/services/api/flickr.photos.search.html): geo/bbox queries "will only return 250 results per page"; "Flickr will return at most the first 4,000 results for any given search query"; geo queries need a limiting factor such as `min_taken_date`. Un-authenticated calls see only Safe content. Split queries by decade to stay under 4,000 results per query.

## Geodata
With `extras=geo` the response gains `latitude`, `longitude`, `accuracy` (1–16, where 16 is street level) and `place_id`/`woeid`. The values are user-placed, so precision varies. Filter on `accuracy >= 14` or flag low accuracy. Commons items are rarely geotagged: commons.flickr.org reports "13% geotagged" for the glasgow tag.

## Dates
`extras=date_taken` returns `datetaken` ("YYYY-MM-DD HH:MM:SS"), `datetakengranularity` (0 exact, 4 month, 6 year, 8 circa) and `datetakenunknown`. This is from the Flickr API docs and was not verified live, because we have no key. Warning: for scans, `datetaken` is often the scan date or upload EXIF. Requiring `max_taken_date<2000` filters most of these out, but expect noise. Cross-check against years in the title and tags.

## Coverage
- **The Commons, tag "glasgow"** (https://commons.flickr.org/tags/glasgow/): "42 photos and 63 illustrations" from 13 members. British Library 63, National Library of Ireland 10, Library of Congress 8, National Galleries of Scotland 8, IWM 6, National Library of Scotland 2, and others. About 13% are geotagged.
- **CC-licensed member photos.** These could not be counted without a key. Openverse (which indexes Flickr CC photos) gave 240 results for "glasgow", but its anonymous results are capped. Examples include "Cranhill Secondary School, Glasgow 1967" (CC BY 2.0). **Estimate:** several hundred to about 2,000 geotagged, openly licensed photos taken before 2000 in the Glasgow bbox. This must be confirmed with the first keyed call, which returns `photos.total`.

## Recommendation
**NEEDS KEY FROM USER.** Ask the user for a Flickr API key (non-commercial) to go in `.env` as `FLICKR_KEY`. First request to run:
```
https://api.flickr.com/services/rest/?method=flickr.photos.search&api_key={FLICKR_KEY}
 &bbox=-4.40,55.80,-4.10,55.92&has_geo=1&license=4,5,7,8,9,10,11,12
 &min_taken_date=1850-01-01%2000:00:00&max_taken_date=1999-12-31%2023:59:59
 &content_types=0&media=photos
 &extras=geo,date_taken,license,owner_name,url_m,url_l,description,tags
 &per_page=250&page=1&format=json&nojsoncallback=1
```
Also run once with `is_commons=1&text=glasgow` (no bbox) to collect Commons items, most of which will then need geocoding.
