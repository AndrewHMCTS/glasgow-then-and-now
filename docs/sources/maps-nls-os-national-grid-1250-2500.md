# NLS: OS National Grid 1:1,250 and 1:2,500 plans, Scotland (1944–1975)

## Summary
Post-war OS National Grid large-scale plans. The 1:1,250 series covers urban areas; Glasgow is covered at 1:1,250 for central areas and 1:2,500 for the outskirts. These are street-level plans that show building outlines and house numbers. NLS publishes them in several editions:
- `scotland_1250_country`: the "Edition A" country-wide 1:1,250 layer.
- `1250_B`: Edition B.
- `1250_C` and the year-split edition A layers (1967–1975): these returned 404 for central Glasgow.

This is the only verified source covering any part of the 1962–1999 gap at street level, and it reaches about 1975.

## Licence
- https://maps.nls.uk/os/national-grid/: "We have just put online out-of-copyright maps, published over 50 years ago." Crown copyright on these published maps has expired.
- OSM wiki (https://wiki.openstreetmap.org/wiki/National_Library_of_Scotland): the newer 1:1,250 and 1:2,500 layers are "all on CC-BY terms so they can be used by OSM".
- Credit: "Reproduced with the permission of the National Library of Scotland" (https://maps.nls.uk/copyright.html).
- Web-use restriction (https://maps.nls.uk/guides/georeferencing/): "Re-use of these layers is intended within a desktop or local environment. If you wish you present these layers online in a public website, please use our Historic Maps API layers." Non-commercial use is free (https://maps.nls.uk/guides/georeferencing/commercial-use).

## Rights value
`open` (CC BY) for local, non-commercial use. Ask maps@nls.uk before any public deployment.

## Access
Verified templates and results:

| Layer | Template | Test tile | Result |
|---|---|---|---|
| 1:1,250 Ed. A | `https://mapseries-tilesets.s3.amazonaws.com/os/scotland_1250_country/{z}/{x}/{y}.png` | z17/63988/40903 | image/png 54.7 KB (Cunningham St, North Hanover St, Cathedral St, "Omnibus Station") |
| | | z20/511907/327229 | image/png 61.9 KB |
| 1:1,250 Ed. B | `https://mapseries-tilesets.s3.amazonaws.com/os/1250_B/{z}/{x}/{y}.png` | z17/63988/40903 | image/png 41.5 KB (same streets, revised) |
| | | z20/511907/327229 | image/png 47 KB |
| 1:2,500 singles | `https://mapseries-tilesets.s3.amazonaws.com/scotland_2500_singles/{z}/{x}/{y}.png` | z17/63988/40903 | image/png 62 KB |

These returned **404** at z17/63988/40903 (no central-Glasgow coverage, or not hosted there):
- `os/1250_C`
- `os/1250_1967`, `os/1250_1968`, `os/1250_1969`, `os/1250_1971`
- `geo.nls.uk/mapdata3/os/1250_A_1972-4`
- `geo.nls.uk/mapdata2/os/1250_A_1975`
- `geo.nls.uk/mapdata2/os/1250_B_1973-5`

Zoom limits: 1:1,250 up to z20, 1:2,500 up to z18 (per the OSM wiki and the z20 checks above). No key is needed.

## Geodata
Georeferenced raster in Web Mercator. Bounds: Scottish towns. The 1:1,250 covers urban areas only.

## Dates
The series spans 1944–1975 (per https://maps.nls.uk/os/). **The edition dates for the Glasgow sheets were not confirmed.** The University of Glasgow describes its own set as "1949-90 National Grid Plans, Glasgow sheets". Edition A is likely 1950s to early 1960s, and Edition B is the 1960s to early 1970s revision. Before finalising the year windows, check one or two sheets in the NLS OS records viewer (https://maps.nls.uk/geo/records/).

## Coverage
Central Glasgow is verified for Edition A and Edition B. Edition C and the 1967–75 year-split layers have no coverage at the test point.

## Recommendation
**Add the 1:1,250 Edition A and Edition B layers.** They give street-level coverage for about 1950–1975 and partly close the 1962–1999 gap.

The 1:2,500 singles layer is optional. Under "highest maxzoom wins" it is always beaten by the 1:1,250 where both exist. Add it only if the UI falls back by bounds.
