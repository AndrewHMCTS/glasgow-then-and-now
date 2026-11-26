# NLS: OS 25-inch (1:2,500) County Series, Scotland (1892–1905 layer)

## Summary
A seamless mosaic of the OS 1:2,500 county series for the settled parts of Scotland. NLS splits it into the tilesets `scotland_1` (South) and `scotland_2` (North). The 1892–1905 layer corresponds to the 2nd edition. It shows individual buildings, which is much more detailed than the MapTiler six-inch layer. Verified for central Glasgow on 2026-11-25.

## Licence
- The OSM wiki (https://wiki.openstreetmap.org/wiki/National_Library_of_Scotland) lists "NLS OS 25-inch County (1892-1905)". NLS default terms are CC BY (https://maps.nls.uk/guides/georeferencing/layers-urls/: "NLS has default CC-BY re-use terms").
- The maps are out of copyright.
- Credit: "Reproduced with the permission of the National Library of Scotland" (https://maps.nls.uk/copyright.html).
- Web-use restriction (https://maps.nls.uk/guides/georeferencing/): "Re-use of these layers is intended within a desktop or local environment. If you wish you present these layers online in a public website, please use our Historic Maps API layers."

## Rights value
`open` (CC BY) for local, non-commercial use. Ask maps@nls.uk before any public deployment.

## Access
- **Verified template:** `https://mapseries-tilesets.s3.amazonaws.com/25_inch/scotland_1/{z}/{x}/{y}.png`. Glasgow is in `scotland_1`. `scotland_2` covers the north.
- **Verification:**
  - z17/63988/40903: image/png, 62.9 KB, showing Holmhead St, Cathedral St and the "Div. of Parly. Burgh & Ward Bdy".
  - z18/127976/81807: image/png, 63.1 KB.
- **Zoom:** up to 18, per the OSM wiki.
- No key is needed.

## Geodata
Georeferenced raster in Web Mercator. Bounds: the settled areas of southern Scotland, including all of Glasgow.

## Dates
The layer spans 1892–1905. The Lanarkshire and Glasgow sheets were revised in the 1890s.

## Coverage
Full coverage of Glasgow.

## Recommendation
**Add.** At z18 it beats `uk-osgb10k1888` (z17) for 1900–1914 under the "highest maxzoom wins" rule.

Gap: a georeferenced XYZ mosaic of the 25-inch **1st edition** (Lanarkshire, about 1858–59) was not found in this survey.
