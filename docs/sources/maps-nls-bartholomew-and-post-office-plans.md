# NLS: Bartholomew maps, including the Glasgow Post Office Directory plans

## Summary
- **Bartholomew Half-Inch (1:126,720), 1897–1907 and 1940–1947.** These are seamless NLS layers, verified on 2026-11-25. At this scale they are of little use for street views.
- **Glasgow Post Office Directory plans by Bartholomew (1904–05 to 1930–31).** NLS catalogues these as single-sheet scans, for example https://maps.nls.uk/rec/5051 and https://maps.nls.uk/rec/5038. **No published XYZ tile URL was found for them.** Any individual georeferenced copies are only available inside the NLS viewer.

## Licence
- The NLS layers list (https://maps.nls.uk/guides/georeferencing/layers-list/) shows both half-inch layers with re-use "CC-BY".
- Credit: "Reproduced with the permission of the National Library of Scotland" (https://maps.nls.uk/copyright.html).
- Web-use restriction: "Re-use of these layers is intended within a desktop or local environment" (https://maps.nls.uk/guides/georeferencing/).
- The individual Post Office plans carry their own "Re-use:" line in the map viewer, and these are mostly CC-BY (NLS).

## Rights value
- Half-inch layers: `open` (CC BY) for local, non-commercial use.
- Post Office plans: `link_only` until a tile layer and its terms are confirmed.

## Access
- **Verified template:** `https://mapseries-tilesets.s3.amazonaws.com/bartholomew_great_britain/{z}/{x}/{y}.png` (1897–1907). Zoom 1–15. The test tile z14/7998/5112 returned image/png, 59 KB.
- **Not verified:** `https://mapseries-tilesets.s3.amazonaws.com/bartholomew/great_britain_1940s/{z}/{x}/{y}.png` (1940–1947, zoom 1–14).
- No key is needed.

## Geodata
- Half-inch layers: georeferenced raster.
- Post Office plans: catalogue records only.

## Dates
- Half-inch: 1897–1907 and 1940–1947.
- Post Office plans: one per directory year, 1904–05 to 1930–31.

## Coverage
- Half-inch: full coverage, but at regional scale.
- Post Office plans: the whole city on single sheets.

## Recommendation
- **Do not add the half-inch layers.** Their scale is too small, and they would never win against existing layers.
- **Post Office plans:** add as `link_only` references in `curated_links.yaml` if wanted. To use them as overlays, ask maps@nls.uk whether georeferenced XYZ versions exist. If not, they could be georeferenced via Allmaps from NLS IIIF manifests.
