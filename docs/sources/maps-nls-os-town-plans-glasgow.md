# NLS: OS large-scale Town Plans of Glasgow (1857–58 and 1892–94)

## Summary
Ordnance Survey town plans of Glasgow at 1:500 (the 1857–58 plan, central part, 206 sheets) and the 1892–94 plan (369 sheets), stitched and georeferenced by the National Library of Scotland. They are served as XYZ PNG tiles from NLS's public S3 bucket and go down to building and street level, which makes them the most detailed historic layers available for Glasgow. Both were verified for central Glasgow on 2026-11-25.

## Licence
- The NLS georeferencing guides say: "NLS has default CC-BY re-use terms, but there are layers which have other re-use terms." Source: https://maps.nls.uk/guides/georeferencing/layers-urls/
- From https://maps.nls.uk/copyright.html: "You are welcome to use some images displayed on the Map Images website for commercial, non-commercial" use. "Use is conditional on provision of attribution." The required credit is "Reproduced with the permission of the National Library of Scotland", and "For online publications, we request that your attribution includes a link to our Map Images website."
- **Restriction on web use.** https://maps.nls.uk/guides/georeferencing/ says: "Re-use of these layers is intended within a desktop or local environment." It adds: "If you wish you present these layers online in a public website, please use our Historic Maps API layers." These town plans are not in the Historic Maps API (MapTiler) set.
- From https://maps.nls.uk/guides/georeferencing/commercial-use: non-commercial use ("use by individuals, community groups, educational bodies, charities, and other non-commercial users") is free. The commercial bands are £200 a year ("Up to 25,000 tiles per month") or £1,000 a year. Contact: maps@nls.uk.
- The plans are 19th-century OS maps, so their Crown copyright has long expired.
- Hotlinking: no explicit ban, but see the restriction on web use above.

## Rights value
`open` (CC BY, attribution required) **as long as Then & Now stays a local, non-commercial app**. Before the app is put on a public website, email maps@nls.uk for permission to use these XYZ layers. Until permission is granted, treat public deployment as not allowed.

## Access
- **Verified tile URL templates** (standard XYZ, not TMS):
  - 1857–58: `https://mapseries-tilesets.s3.amazonaws.com/towns/glasgow1857/{z}/{x}/{y}.png`
  - 1892–94: `https://mapseries-tilesets.s3.amazonaws.com/towns/glasgow1894/{z}/{x}/{y}.png`
- **Verification (2026-11-25).** The fetch tool does not show response headers. A successful fetch returned an image body; failures were reported as explicit HTTP errors.
  - glasgow1857 z17/63988/40903: image/png, 43.8 KB, shows streets around Cathedral St.
  - glasgow1857 z19/255953/163614: image/png, 48.3 KB.
  - glasgow1857 z20/511907/327229: image/png, 42.2 KB.
  - glasgow1857 z21/1023814/654458: HTTP 404.
  - glasgow1894 z17/63988/40903: image/png, 48.6 KB, shows Holmhead St, Cathedral St and the Queen St station cutting.
- **Outdated URLs.** `https://geo.nls.uk/maps/towns/glasgow1857/{z}/{x}/{-y}.png` and `.../glasgow1894/...` are still listed on the OSM wiki (https://wiki.openstreetmap.org/wiki/National_Library_of_Scotland), but they now return **HTTP 404** in both XYZ and TMS form. Do not use them.
- **Zoom.** Tiles exist up to z20 (z21 returns 404). The OSM wiki lists the series as `tms[20]`. Use minzoom of about 12, because at lower zooms the layer covers only a tiny area.
- No API key or authentication is needed. The bucket is public S3 with no published rate limits. Be a polite client: a browser map with normal caching is fine, but do not bulk-download.

## Geodata
These are georeferenced raster mosaics in Web Mercator, so no geocoding is needed. Bearing does not apply. Bounds:
- 1857–58: the central city only (the "central part" of Glasgow).
- 1892–94: roughly the municipal area of the 1890s.

## Dates
- 1857–58 survey. Source: https://maps.nls.uk/towns/glasgow.html, "Town Plan of Glasgow (central part) Surveyed: 1857-8 Scale: 1:500 206 map sheets".
- 1892–94 survey (369 sheets).
- Precision is a span of survey years.

## Coverage
Glasgow is the target. The 1857 plan covers the medieval and merchant city, the West End fringe, and the Gorbals and Tradeston areas near the river. The 1894 plan covers much more of the city. Outside these extents the layer is transparent.

## Recommendation
**Add both.** They are the most-wanted street-level layers and fill the pre-1885 gap (1857).

Caveat for the UI: the app currently shows a single layer per year, chosen by "highest maxzoom wins". Outside a town plan's extent the map would then be blank. Either stack the town plan over the six-inch or 25-inch layer for the same period, or fall back by bounds.

Attribution: `Reproduced with the permission of the National Library of Scotland` (CC BY), with a link to https://maps.nls.uk/.
