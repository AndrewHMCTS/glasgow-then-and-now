# Flickr groups (for example "Old Views of Glasgow")

Assessed 2026-11-25. This covers Flickr **group pools**, as distinct from Flickr Commons. This was an assessment only. No API calls were made, and no member names were recorded.

## Summary
There is no group called exactly "Old Glasgow". The closest is **"Old Views of Glasgow"** (group NSID `571987@N21`, https://flickr.com/groups/571987@N21/). Its description is "Old or vintage pictures of Glasgow, Scotland." It has 109 members and 544 photos, and was created on 7 November 2007. Related pools: "Vintage Scotland" (`14801912@N24`, photos "must be pre-21stC") and the general "Glasgow" pool (https://www.flickr.com/groups/glasgow/). Yes: `flickr.photos.search` accepts both `group_id` and `license`, so CC or PD photos inside a pool can be found in a single query. The catch is that a licence on a Flickr scan of an old photo is only valid if the uploader actually holds the rights, and for pool content that is often not the case.

## Licence
- Each photo carries its owner's chosen licence (https://www.flickr.com/services/api/flickr.photos.licenses.getInfo.html). The IDs are: 0 All Rights Reserved, 1–3 and 14–16 CC NC/ND variants, 4 CC BY 2.0, 5 CC BY-SA 2.0, 6 CC BY-ND 2.0, 7 "No known copyright restrictions" (meant for Commons institutions), 8 US Government Work, 9 CC0, 10 Public Domain Mark, 11 CC BY 4.0, 12 CC BY-SA 4.0, 13 CC BY-ND 4.0.
- Flickr API Terms (https://www.flickr.com/services/api/tos/): apps must "Comply with any requirements or restrictions imposed on usage of the photos by their respective owners". They must not "Cache or store any Flickr user photos other than for reasonable periods", and must remove photos that are made private or that owners ask to have removed. They must display "This product uses the Flickr API but is not endorsed or certified by SmugMug, Inc."
- Flickr Community Guidelines: "pages on other web sites that display content hosted on flickr.com must provide a link from each photo or video back to its page on Flickr" (archived copy, https://webarchive.library.unt.edu/web/20170118203039/https://www.flickr.com/help/guidelines). The developer guide adds that you shouldn't link to static image URLs without linking back (https://www.flickr.com/services/developer/community/).
- **Licence-laundering risk:** in "old views" pools many uploads are scans of postcards, archive prints or newspaper photos. An uploader who applies CC BY to someone else's photograph doesn't make it open. Only treat a photo as open when (i) the uploader is plausibly the photographer (for example their own 1970s–80s snaps), or (ii) the work is demonstrably out of copyright in the UK (for example a pre-1900 postcard), and the licence is consistent with that.

## Rights value
- `open` only for photos with licence ID 4, 5, 9, 10, 11 or 12 **that pass manual provenance review**. Exclude ND (6, 13) when we crop or tile images. Exclude NC (1–3, 14–16) unless the project confirms it is non-commercial and records NC in the attribution. Treat 7 as `open` only where the uploader is a Commons institution.
- All others: `link_only` (metadata plus the Flickr photo page URL).

## Access
- REST API with an API key. Flickr's help centre says requesting API keys is "available exclusively to Pro subscribers" (https://www.flickrhelp.com/hc/en-us/articles/4404070036884-Flickr-API). The long-standing guideline is to stay under 3,600 queries per hour per key (https://www.flickr.com/services/developer/api/).
- `flickr.photos.search` (https://www.flickr.com/services/api/flickr.photos.search.html) has these relevant parameters:
  - `group_id`: "only matching photos posted to the group's pool will be returned"
  - `license`: "Multiple licenses may be comma-separated"
  - `has_geo`, `bbox` and `min_taken_date`
  - `extras=license,date_taken,geo,owner_name,url_*`
  - Caps: "at most the first 4,000 results for any given search query", and geo queries return 250 per page.

  An example query, not executed: `method=flickr.photos.search&group_id=571987@N21&license=4,5,9,10,11,12&extras=license,date_taken,geo,owner_name,url_m`.
- `flickr.groups.pools.getPhotos` has **no** licence filter. It only returns `license` as an extra (https://www.flickr.com/services/api/flickr.groups.pools.getPhotos.html).
- Existing project helpers apply: the generic User-Agent, `get_with_retry`, and rate limits.

## Geodata
Optional per-photo coordinates (`has_geo`, with lat/lon/accuracy via `extras=geo`). In vintage pools many photos have no geotag, or are geotagged where they were scanned rather than where they were taken. Titles and descriptions often give the street. Flickr has no bearing field.

## Dates
`date_taken` with `datetakengranularity` (0 = exact, 4 = month, 6 = year, 8 = circa). For scans this is often the **scan** date, not the photo date, so prefer a year parsed from the title or description through `ingest/date_parse.py`.

## Coverage
Small. "Old Views of Glasgow" holds 544 photos, and the openly licensed, provenance-clean subset is probably a few dozen. "Vintage Scotland" and the general Glasgow pool would add a few more. Estimated, not queried.

## Recommendation
- **(a) Ingest is possible but low-yield.** The group_id plus licence filter works as described. If built, it should be a small extension of a Flickr connector, possibly one shared with Flickr Commons. It would need a mandatory manual-review flag before any record becomes `open`, and should default to `link_only`.
- Priority: low. Flickr Commons and Wikimedia Commons will deliver far more provenance-clean material for the same effort.
- Always show the owner name, the licence and a link back to the Flickr photo page, plus the SmugMug non-endorsement notice.
