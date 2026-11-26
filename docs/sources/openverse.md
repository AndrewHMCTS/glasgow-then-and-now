# Openverse

## Summary
Openverse is a CC-image meta-search engine, mostly indexing Flickr. Its responses have no coordinates and no taken date, and anonymous access is capped. Querying Flickr directly is strictly better.

## Licence
Per item: `license` + `license_version` (e.g. `by-sa` `2.0`, `by-nc-sa` `2.0`) (verified).

## Rights value
Would follow the underlying licence. Not used.

## Access
- **Endpoint (verified, no key):** `https://api.openverse.org/v1/images/?q=glasgow&license_type=all&page_size=N`
- Anonymous limits (from response headers): 100 requests per minute burst, 1,000 per day sustained.

## Geodata
None.

## Dates
Only `indexed_on`. No taken date.

## Coverage
`result_count` **240** for "glasgow" (anonymous results are capped). Includes e.g. "Cranhill Secondary School, Glasgow 1967" (Flickr, CC BY 2.0).

## Recommendation
**SKIP.** Use the Flickr API instead.
