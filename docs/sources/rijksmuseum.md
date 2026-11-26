# Rijksmuseum (Linked Open Data Search API)

## Summary
The Rijksmuseum holds a strong set of **pre-1920 Glasgow photographs**. The core is Thomas Annan's *Old Closes and Streets of Glasgow* (taken 1868, printed 1877), plus later street views (e.g. 1913). All are public domain, with IIIF images and no API key. Records carry only city-level place data, but titles name the street or close (e.g. "Close, No. 148 High Street"), so they can be geocoded. This fills the pre-1950 gap directly.

## Licence
- Item record (https://id.rijksmuseum.nl/200407685, verified): the image is "Public Domain" with URI `https://creativecommons.org/publicdomain/mark/1.0/`, and the linked digital object carries a Right of `https://creativecommons.org/publicdomain/zero/1.0/` (CC0 1.0).
- The Rijksmuseum data policy (https://www.rijksmuseum.nl/en/data/policy) says it provides images and metadata "without restrictions on reuse" and waives rights "by using the Creative Commons Zero (CC0) Public Domain Statement".
- Europeana mirrors the same items with `rights: http://creativecommons.org/publicdomain/mark/1.0/`.

## Rights value
`open`. Attribution: `Thomas Annan / Rijksmuseum, Public Domain`, plus a link to the object page.

## Access
- **Search (verified, no key):** `https://data.rijksmuseum.nl/search/collection?title=Glasgow&type=foto` returns a Linked Art `OrderedCollectionPage` with `partOf.totalItems`, up to 100 `orderedItems` (`{id, type}`) per page, and a `next.id` URL with `pageToken`. Other parameters: `description`, `creator`, `creationDate` (wildcards, e.g. `18*`), `imageAvailable=true`, `technique`, `memberOfSetId`.
- **Detail:** dereference each `https://id.rijksmuseum.nl/<id>` to get Linked Art JSON-LD (verified).
- **Images:** IIIF, e.g. `https://iiif.micr.io/QrRcG/full/max/0/default.jpg`. Request `full/1024,/0/default.jpg` for display.
- **Key/limits.** The docs (https://data.rijksmuseum.nl/docs/search) say "No API key is needed" and no rate limit is published. Throttle to about 1 request per second. The older `rijksmuseum.nl/api` with a Rijksstudio key is deprecated. Bulk dumps, OAI-PMH and LDES are also offered.

## Geodata
None at coordinate level. Place is `Glasgow` (Rijksmuseum `https://id.rijksmuseum.nl/2302540`, TGN 7017283, Wikidata Q4093). Street names are in the titles ("Close, No. 148 High Street", "Steeg nabij High Street in Glasgow"), so we need geocoding through our `/geocode` route or a manual lookup table. No bearing.

## Dates
A Linked Art timespan with `begin_of_the_begin` and `end_of_the_end`, e.g. "1868 - 1877" (1868-01-01 to 1877-12-31). The record notes "1868 (opname), 1877 (afdruk)", which means taken 1868 and printed 1877. Use the earlier date as the taken year.

## Coverage
- `title=Glasgow&type=foto`: **`partOf.totalItems` = 117** (verified).
- `description=Glasgow&type=foto`: 7.

All are pre-1950, mostly 1868–1877, with some up to about 1913. Expect a few non-street items and duplicate prints.

Example (field list from https://id.rijksmuseum.nl/200407685): object number `RP-F-F80007`; titles "The Slums of Glasgow" and "Close, No. 148 High Street"; series "Old Closes and Streets of Glasgow"; creator Thomas Annan (photographer); timespan 1868–1877; technique carbon print; image `https://iiif.micr.io/QrRcG/full/max/0/default.jpg`; page `https://www.rijksmuseum.nl/nl/collectie/object/RP-F-F80007--...`.

## Recommendation
**INGEST NOW**, with title-based geocoding. Store the record as undated-location (or city centroid with a low-precision flag) until it is geocoded. Request:
`GET https://data.rijksmuseum.nl/search/collection?title=Glasgow&type=foto&imageAvailable=true`, follow `next.id`, then `GET https://id.rijksmuseum.nl/<id>` with `Accept: application/ld+json`. The same items appear in Europeana (dataset `90402`), so exclude `DATA_PROVIDER:Rijksmuseum` there.
