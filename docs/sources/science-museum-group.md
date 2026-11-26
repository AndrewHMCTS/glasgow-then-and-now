# Science Museum Group (National Science and Media Museum): Annan Glasgow photographs

Assessed 2026-11-25.

## Summary
SMG holds Thomas Annan's Glasgow carbon prints of 1868, for example:
- "King Street", 1868, object 1987-5201/22: https://collection.sciencemuseumgroup.org.uk/objects/co8227090/king-street
- "Close, No 46 Saltmarket"
- "Head of High Street"
- "Bell Street, from High Street"
- "Low Green Street"

It also holds the 1900 photogravure series (co203751). A collection search for `glasgow annan` returns **525 results (378 objects)**, and the "Non-Commercial Use" image filter gives **75** (https://collection.sciencemuseumgroup.org.uk/search?q=glasgow%20annan).

## Licence
- Datasets page (https://coimages.sciencemuseumgroup.org.uk/datasets/index.html):
  - "Data in the title, made, maker and details fields are released under Creative Commons Zero."
  - "Descriptions and all other text content are licensed under a Creative Commons Attribution 4.0 licence."
  - "Attribution should be made to '© The Board of Trustees of the Science Museum'".
  - Images are licensed per image; use only those under CC BY-NC-SA 4.0, CC BY-NC-ND 4.0 or OGL v3.0.
  - "Images must not be harvested from our IIIF and Zoom endpoints, we will block access and may act again anyone doing so."
- The King Street record shows "License this image for commercial use at Science and Society Picture Library" and "© The Board of Trustees of the Science Museum".

## Rights value
- Metadata: free to store. Titles, dates and makers are CC0.
- Images under CC BY-NC-SA or CC BY-NC-ND: `link_only` by default. They could be `open` only if the project owner confirms non-commercial use and the licence fields support NC.
- Images under OGL v3.0: `open`, with attribution.

## Access
- Collection API (JSON:API, `application/vnd.api+json`; the site says "All our collection data can be accessed via our Collection API").
- Static bulk JSON/CSV: "Object records with CC images", 150,355 records, 145 MB zip; "Object records, all", 525,595 records.
- The about page says the exports are for "academic or personal research use with attribution".
- No auth. No published rate limit.
- **Do not harvest images from the IIIF or Zoom endpoints.** Filter the bulk dump offline instead of crawling.

## Geodata
Place names only. For example, King Street has "Made: Merchant City" and a description saying it is "in the east end of Glasgow off the High Street". Addresses come from the plate titles, so they need geocoding.

## Dates
Year ("1868"), or full date for some records ("August 1884").

## Coverage
About 40–60 distinct Annan Glasgow street plates, plus Glasgow-made objects (trams, locomotives) that are not relevant. **Estimate: 50–100 relevant Glasgow street photographs, 1868–1900.**

## Recommendation
**LINK-ONLY CURATED** (from the bulk dump, filtered offline for Annan plus Glasgow). This becomes **INGEST NOW** if the owner accepts CC BY-NC-SA/ND, displaying images via the record's own image URL and never by harvesting IIIF. Low marginal value, because the same plates exist as public domain on Commons.
