# David Rumsey Map Collection (Georeferencer / Old Maps Online)

## Summary
A large collection with georeferencing hosted by Klokan's Georeferencer, which provides WMTS, TileJSON and XYZ for processed maps. Its Glasgow holdings appear to be small-scale maps only, for example Weller's 1863 "Environs of Glasgow" and the Lowry engraving. No Glasgow street plan with georeferencing was found.

## Licence
From https://www.davidrumsey.com/about:
- "This work is licensed under a Creative Commons License" (linked to CC BY-NC-SA 3.0).
- Images may be reproduced "not for commercial use".
- Credit: "David Rumsey Map Collection, David Rumsey Map Center, Stanford Libraries".

## Rights value
`open` with CC BY-NC-SA attribution would be acceptable for a non-commercial app. **However, no tile URL could be verified, so treat it as `link_only`.**

## Access
- Georeferencer pages (`davidrumsey.georeferencer.com/maps/{uuid}/`) redirect (302) to `davidrumsey.oldmapsonline.org`, which returned **HTTP 403** to our client.
- The LUNA search (`davidrumsey.com/luna/...`) returned only a "Verifying your access..." bot check.
- Automated access is therefore blocked. Do not scrape.

## Geodata
Georeferenced via control points. Tiles are available only from the Georeferencer, when it can be reached.

## Dates
Publication year per item.

## Coverage
Glasgow coverage is minimal and small scale.

## Recommendation
**Skip.** It adds nothing at street level for Glasgow, and the tile endpoints are behind bot protection.
