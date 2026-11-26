# Internet Archive

## Summary
The Internet Archive's image search for Glasgow is dominated by David Rumsey maps, Swedish maritime archive ship photos (with "Hemort: Glasgow" meaning home port), Met mirror items and unrelated "Glasgow" places. Most items have no `licenseurl`, and there is no geodata. Low value.

## Licence
Per item in `licenseurl`, which is mostly missing. Of 15 sampled title matches, only 2 had one: `http://creativecommons.org/licenses/by-nc-nd/4.0/` (Concordia "Glasgow 1989"). David Rumsey items are CC BY-NC-SA on the Rumsey site.

## Rights value
`link_only` by default, because most items have no licence. Items with an explicit PD, CC0, CC BY or CC BY-SA `licenseurl` could be `open`, but we saw none in the sample.

## Access
- **Advanced search (verified, no key):** `https://archive.org/advancedsearch.php?q=<lucene>&fl[]=identifier&fl[]=title&fl[]=date&fl[]=licenseurl&fl[]=collection&rows=N&output=json`
- The Scrape API (`/services/search/v1/scrape`) is for deep paging. Item metadata is at `https://archive.org/metadata/<identifier>`.
- No published hard rate limit. Be polite.

## Geodata
None in the search fields.

## Dates
`date` as ISO (`1889-01-01T00:00:00Z`), year precision.

## Coverage
Live `numFound`:
- `glasgow AND mediatype:image AND date:[1800-01-01 TO 1999-12-31]`: **685**, mostly maps.
- `title:glasgow AND mediatype:image AND date:[...] AND -collection:david-rumsey-map-collection`: **42**, mostly ship-register photos.

Only a handful are Glasgow street views (e.g. "Glasgow (Black's Picturesque Tourist Of Scotland 1889)").

## Recommendation
**SKIP.**
