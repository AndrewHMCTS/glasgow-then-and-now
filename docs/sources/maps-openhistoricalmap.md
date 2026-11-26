# OpenHistoricalMap (vector)

## Summary
A crowd-sourced historical vector map with `start_date` and `end_date` on features. **The data licence is CC0, not ODbL.** Glasgow has some content. In a central Glasgow bounding box (55.85,-4.27,55.87,-4.23), Overpass counted 103 nodes and 470 ways across highways, buildings, railways and features with `start_date`. A sample of dated ways was dominated by M8 motorway segments dated 1968–1971. Across a wider Glasgow box (55.83,-4.32,55.89,-4.18), 876 elements had an `end_date`. Coverage is patchy: mostly roads, railways and tramways from individual mappers (see the OHM diary of user Hunterston on Glasgow and Ayrshire railways).

## Licence
From https://www.openhistoricalmap.org/copyright: "OpenHistoricalMap data is dedicated to the public domain under a Creative Commons CC0 dedication." The suggested credit is "Map data courtesy of the OpenHistoricalMap project, in the public domain unless otherwise noted." Some features carry their own `license=*` tag.

## Rights value
`open`. Credit is requested but not required.

## Access
- Vector tiles: `https://vtiles.openhistoricalmap.org/maps/osm/{z}/{x}/{y}.pbf`
- **Verification:** z14/7998/5112 returned application/x-protobuf, 78.4 KB. Layers include `transport_lines`, `buildings`, `landuse_areas`, `water_areas` and `place_points_centroids`, with `start_date` attributes.
- Overpass: `https://overpass-api.openhistoricalmap.org/api/interpreter`
- No key is needed.

## Geodata
Vector features in WGS84.

## Dates
ISO-style `start_date` and `end_date` strings (year, month or day precision). Filtering by date is done client-side, for example with the MapLibre `@openhistoricalmap/maplibre-gl-dates` plugin.

## Coverage
Low to moderate for Glasgow. It is useful for roads and railways in the 1960s–1970s, such as the M8 build-out, but it is not a substitute for a map image.

## Recommendation
**Optional later.** It cannot go into `map_layers.yaml`, which takes raster XYZ only. It could become a vector "what existed in year X" overlay for 1962–1999, where it has some unique content. Not a priority.
