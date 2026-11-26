# Historic Environment Scotland: Canmore / trove.scot (NRHE)

Assessed 2026-11-25.

## Summary
Canmore, the National Record of the Historic Environment (NRHE), now lives on trove.scot. canmore.org.uk 301-redirects to `https://www.trove.scot/...`, and HES says Canmore was switched off on 24 June 2025. There are two separate things here:
1. **Site point records.** These are open data (OGL v3) and can be queried through an ArcGIS REST MapServer. Each record has British National Grid coordinates, a name, a site type and a `URL` to `https://www.trove.scot/place/<CANMOREID>`.
2. **Archive images.** These include many historic Glasgow photographs, Valentine postcard copies and Bedford Lemere copies. They are **not** open: each image carries its own Canmore/Trove licence class ("Full", "Limited", "Educational", "Legacy Agreement/Bespoke" and so on), and none of these permit public display by a third party.

## Licence
- **Spatial data (site points), OGL.** The HES portal terms (https://portal.historicenvironment.scot/termsandconditions) say: "All spatial downloads, except for Historic Landuse Assessment data, are available for use under the Open Government Licence for public sector information." Required attribution: "Contains Historic Environment Scotland and OS data © Historic Environment Scotland and Crown Copyright and [database right] (year), licensed under the Open Government Licence v3.0."
- The spatialdata.gov.scot metadata record (https://spatialdata.gov.scot/geonetwork/srv/api/records/7a88a997-9a9b-4afb-8e92-2b04f8178aab) lists the constraint "Open Government Licence", with the attribution "Contains Historic Environment Scotland and Ordnance Survey data © Historic Environment Scotland - Scottish Charity No. SC045925 © Crown copyright and database right [year]".
- Every feature returned by the REST service carries `"LICENCE":"Open Government Licence"` (verified, see Access).
- **Caveat.** The same portal terms page also has a general "Use of Data" section that limits downloads to private or non-commercial use. The more specific OGL statement for spatial downloads governs the point layer, but credit HES exactly as above.
- **Images, not open.** In search-indexed Canmore records, the "Full" licence reads in effect that material may be copied and displayed "for licensed personal use at home, or for educational institution use on a secure intranet". "Limited" records say "you may solely view this material on the Canmore Site. No other use is permitted." The legacy Canmore terms say "free use is limited to personal, individual and educational use. No permission is given for any commercial use, distribution or reproduction". A trove.scot help page, seen via search snippet only, says the "Use this image" button allows download for personal or educational use after accepting licence terms.
- **Not verified directly.** trove.scot returned **HTTP 403** to every automated fetch, including the terms page, `/robots.txt` and the help pages. The image terms above therefore come from search-engine snippets of the legacy canmore.org.uk pages and must be confirmed by a human before anything is relied on.

## Rights value
- Site point records (metadata and outbound link to the trove.scot place page): `link_only`. The metadata itself is OGL, so we may store and redistribute it with the attribution.
- Images: `link_only`. Never fetch, proxy or hotlink trove.scot image files.

## Access
- **ArcGIS REST, verified.** `https://inspire.hes.scot/arcgis/rest/services/CANMORE/Canmore_Points/MapServer/0` (layer "Terrestrial", esriGeometryMultipoint, WKID 27700, maxRecordCount 1000).
  - Count query: `.../query?where=COUNCIL='GLASGOW, CITY OF'&returnCountOnly=true&f=json` returned `{"count":10958}`.
  - `resultRecordCount` returned `"Pagination is not supported."` Use `returnIdsOnly=true` (verified: it returns `objectIdFieldName: "FID"` and an ID array), then fetch with `objectIds=` in batches of 1000 or fewer.
  - Example feature (CANMOREID 44336): `"NMRSNAME":"GLASGOW, WINDMILLCROFT","SITETYPE":"WINDMILL (PERIOD UNASSIGNED)","GRIDREF":"NS 5867 6647","ACCURACY":"NGR given to the nearest 10m","URL":"https://www.trove.scot/place/44336","XCOORD":258670,"YCOORD":666470,"LICENCE":"Open Government Licence"`.
- **Other routes.** There is also a bulk zip (`Canmore_Points.zip`) from https://portal.historicenvironment.scot/downloads/canmore ("a map index to over 350,000 site locations"), a WMS, and an Atom feed (https://inspire.hes.scot/AtomService/HES_AtomService.atom.en.xml).
- **No auth.** inspire.hes.scot has no robots.txt (404), and no published rate limit was found. Be gentle: sequential requests, about 1 per second.
- **Image and archive records** (trove.scot): HTML only, 403 to automated clients. Do not scrape.

## Geodata
Site points give OSGB36 / BNG easting and northing (`XCOORD`/`YCOORD`, EPSG:27700), which need reprojecting to WGS84. Accuracy is stated per record (for example "nearest 10m"). There is no bearing. Image records sit under a place and inherit its location.

## Dates
`ENTRYDATE`/`LASTUPDATE` are epoch-millisecond catalogue dates, **not** the date of the depicted scene. Site records have no photo date. Image dates (on trove.scot) are free text such as "c. 1890" or "1929".

## Coverage
- 10,958 site records in the council area "GLASGOW, CITY OF" (verified count), including 658 with `BROADCLASS='COMMERCIAL'`.
- The image count for Glasgow is unknown because trove.scot is not reachable. Search results show dozens of Glasgow collection items (Valentine postcard copies, c.1890 Annan copies, 1927–31 Aerofilms obliques, SDD survey photos), so this is probably several thousand images. That figure is an estimate and not verified.

## Recommendation
**LINK-ONLY CURATED, plus use as a gazetteer.** Do not ingest images. The point layer is OGL and well geolocated, so there are two worthwhile options:
- Use it as a building-name gazetteer (`NMRSNAME`/`ALTNAME` to coordinates) to geocode address-only sources such as Annan's "Close No. 118 High Street".
- Optionally add selected Glasgow building places as `link_only` records pointing to `trove.scot/place/<id>`. They have no photo date, so they fit poorly on a by-year map.

For image reuse, ask trove@hes.scot (see the survey file).
