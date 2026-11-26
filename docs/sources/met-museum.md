# The Metropolitan Museum of Art Open Access

## Summary
The Met has a CC0 open-access collection with a public API. However, `collectionapi.metmuseum.org` returned **HTTP 410 Gone** to both of our requests. Its Glasgow content seen via the Internet Archive mirror is architectural drawings (e.g. "Perspective Elevation of Reverend Mr. Gaird's Church, Glasgow", 1858), not street photographs.

## Licence
Open Access objects are CC0 (https://www.metmuseum.org/policies/image-resources). The live API was not verifiable.

## Rights value
`open` for `isPublicDomain: true` objects. Moot while the API is unavailable.

## Access
Tried:
- `https://collectionapi.metmuseum.org/public/collection/v1/search?q=glasgow&hasImages=true&dateBegin=1800&dateEnd=1999`: **410**
- `...search?hasImages=true&q=glasgow`: **410**

The fallback is the Open Access CSV (https://github.com/metmuseum/openaccess).

## Geodata
None (city or country strings only).

## Dates
`objectBeginDate`/`objectEndDate` as integers. Not verified.

## Coverage
Unknown, likely under 10 relevant items.

## Recommendation
**SKIP.**
