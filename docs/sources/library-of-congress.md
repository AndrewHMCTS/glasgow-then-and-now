# Library of Congress (Photochrom Print Collection)

## Summary
The LoC Photochrom collection has colour views of Glasgow from about 1890–1900 (Photoglob Zürich and Detroit Publishing). Expected subjects include George Square, Glasgow Bridge, the Cathedral, the University, the Broomielaw and St Enoch Station. The set is small but high quality and pre-1950. **Our fetcher received HTTP 403 for every loc.gov URL**, including `?fo=json` endpoints and the rights page, so the count and fields below are not verified live.

## Licence
Individual Photochrom records give the rights advisory "No known restrictions on publication" (e.g. https://www.loc.gov/item/2008679689, via search snippet). An archived 2008 Photochrom rights page said the images are treated as public domain. The LoC asks for a credit line: "Library of Congress, Prints & Photographs Division, Photochrom Collection, <reproduction number>". The current rights page, https://www.loc.gov/collections/photochrom-prints/about-this-collection/rights-and-access/, returned 403 to us and needs a human check.

## Rights value
`open` **only** for items whose `rights_advisory` is exactly "No known restrictions on publication" **and** whose full image is offered online. Everything else is `link_only`.

## Access
- **Endpoint (documented, not verified):** `https://www.loc.gov/collections/photochrom-prints/?q=glasgow&fo=json&c=100`, plus item JSON at `https://www.loc.gov/item/<lccn>/?fo=json`.
- No key or auth is needed.
- **Limits** (https://www.loc.gov/apis/json-and-yaml/working-within-limits/): 20 requests per minute, with a 1-hour block if exceeded. The LoC may return 429 or CAPTCHA pages under load.
- **robots.txt:** `Crawl-Delay: 5`, and `/search` and `/pictures/search` are disallowed. Use `/collections/.../?fo=json`, not `/pictures/search`.
- The 403 suggests the LoC blocks some automated or cloud clients. Test from the user's machine with the generic User-Agent before building.

## Geodata
None at coordinate level. Location appears as subject or place strings (e.g. "Scotland--Glasgow") and in the title ("Glasgow Bridge, Glasgow, Scotland"), so geocode from the title. No bearing.

## Dates
Ranges such as "between ca. 1890 and ca. 1900" (the Glasgow Bridge record LCCN 2001706006 gives "between 1890 and 1900", published 1905). Parse with `date_parse.py` range or circa handling and use 1890–1900.

## Coverage
Not verified (403). The Flickr Commons "glasgow" tag shows 8 LoC items. **Estimate: about 15–30** Glasgow photochroms.

Expected item fields: `title`, `date`, `id`, `image_url[]`, `location[]`, `subject[]`, `rights_advisory` and `access_restricted`. These are not verified.

## Recommendation
**INGEST NOW (small, after a manual access check).** First confirm `curl -A "<generic UA>" "https://www.loc.gov/collections/photochrom-prints/?q=glasgow&fo=json&c=100"` returns JSON from the user's network. If it does, a one-shot connector with a 5 s delay is enough. If loc.gov keeps blocking, use the 8 LoC items on Flickr Commons (licence 7) through the Flickr connector.
