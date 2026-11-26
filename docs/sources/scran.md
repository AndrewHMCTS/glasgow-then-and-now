# SCRAN

Assessed 2026-11-25.

## Summary
SCRAN is Historic Environment Scotland's educational image service, which aggregates images from many Scottish museums, archives and libraries. `https://www.scran.ac.uk/` now **301-redirects to `https://www.trove.scot/`**. HES says trove.scot "combines information from our Historic Environment Portal, Canmore, SCRAN, and Property in Care Collections".

## Licence
- SCRAN was licensed for education. A University of Edinburgh library guide (https://library.ed.ac.uk/finding-resources/library-databases/database-includes/includes-s/databases-scran) describes it as "Access to full resources is available under licence only, the terms of which restrict use of the material for no profit, no proliferation use in education."
- SCRAN's own blog (blogs.glowscotland.org.uk/glowblogs/scranblog) pointed other uses to "Buying Images & Licensing Requests" and to scran@scran.ac.uk.
- Many SCRAN images are third-party contributions (for example from Glasgow Museums or NTS), so HES cannot grant blanket reuse.
- Current trove.scot terms could not be read, because the site returns HTTP 403 to automated fetches.

## Rights value
`link_only`.

## Access
No separate service exists any more; it redirects to trove.scot. That is HTML only and returns 403 to automated clients. There was never a public API. Do not scrape.

## Geodata
Place-linked, through Canmore/Trove place records. Coordinates come from the parent place, not the image.

## Dates
Free-text dates on records.

## Coverage
Unknown for Glasgow. It overlaps heavily with Canmore/Trove and with contributor collections (Glasgow Museums, NTS, NMS).

## Recommendation
**SKIP as a separate source.** Treat it as part of trove.scot (see `hes-canmore-trove.md`). Where a SCRAN image comes from a contributor, it is better to go to the contributor directly, for example Glasgow Museums.
