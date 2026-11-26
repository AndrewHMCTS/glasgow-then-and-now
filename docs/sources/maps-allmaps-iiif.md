# Allmaps (IIIF georeference annotations)

## Summary
Allmaps stores georeference annotations for IIIF images and turns them into XYZ tiles through the Allmaps Tile Server (https://observablehq.com/@allmaps/allmaps-tile-server). The tile server is "a Node.js proxy server that transforms IIIF tiles to XYZ map tiles". A web search for Glasgow annotations on annotations.allmaps.org found **no Glasgow map**. The annotations found were for Birmingham, Shropshire, London and the south coast.

## Licence
Allmaps annotations are community data. The licence of the **image** is set by the institution holding the IIIF image (for example NLS CC BY, or Princeton). Attribution example from tutorials: "Allmaps contributors" plus the holding institution.

## Rights value
Decide per map based on the source institution. Use `link_only` until a specific map and its rights are identified.

## Access
- Annotations: `https://annotations.allmaps.org/maps/{mapId}` (JSON).
- XYZ tiles: `https://allmaps.xyz/maps/{mapId}/{z}/{x}/{y}.png`. This pattern comes from the Allmaps tile-server docs and was **not verified**, because no Glasgow map ID was found.
- No key is needed.

## Geodata
Ground control points in WGS84, warped on the fly.

## Dates
Taken from the source item's metadata.

## Coverage
No Glasgow maps found. One candidate is Princeton's "Residential land use 1965, Glasgow" (https://geodiscovery.uwm.edu/catalog/princeton-zs25xb27m, IIIF image at iiif-cloud.princeton.edu). It lists Allmaps as its georeferencing tool, but no annotation could be loaded. It is a thematic map.

## Recommendation
**Not now.** Allmaps is the best route if the project later wants to georeference NLS IIIF scans itself, for example the Bartholomew Post Office Directory plans of the 1900s–1930s. Those scans are CC-BY (NLS) and available as IIIF from NLS.
