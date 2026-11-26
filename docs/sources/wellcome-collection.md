# Wellcome Collection

## Summary
The Wellcome Collection has an open catalogue API with IIIF images under PDM or CC BY 4.0. Its Glasgow material is mostly medical and institutional (asylums, hospitals, the "Glasgow Spy Case" photographs), with only a few street views (e.g. "Glasgow", 1910, via Europeana). There is no geodata.

## Licence
Per image: `locations[0].license`, e.g. `{"id":"pdm","label":"Public Domain Mark"}` or `{"id":"cc-by","label":"Attribution 4.0 International (CC BY 4.0)"}` (verified).

## Rights value
`open` for `pdm`, `cc-0`, `cc-by` and `cc-by-sa`. All others are `link_only`.

## Access
- **Endpoint (verified, no key):** `https://api.wellcomecollection.org/catalogue/v2/images?query=glasgow&pageSize=N`. Adding `include=source.contributors,source.production` gave HTTP 400 for images. Fetch dates from `https://api.wellcomecollection.org/catalogue/v2/works/<source.id>?include=production` instead.
- IIIF: `https://iiif.wellcomecollection.org/image/<id>/info.json`.

## Geodata
None. Geocode from the title.

## Dates
On the work record (`production[].dates[].label`), as free text. Not verified.

## Coverage
`totalResults` **362** for `query=glasgow` (images). **Estimate:** about 20–50 relevant Glasgow buildings and streets, mostly 19th century.

## Recommendation
**SKIP** for now. Its street-view items are reachable through Europeana (`DATA_PROVIDER: Wellcome Collection`). Revisit if pre-1950 coverage is still thin.
