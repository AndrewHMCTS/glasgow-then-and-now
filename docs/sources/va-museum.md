# Victoria and Albert Museum: Glasgow photographs

Assessed 2026-11-25.

## Summary
The V&A holds "Glasgow City Improvement Trust: Old Closes and Streets, A Series of Photogravures, 1868-1889" (Annan). An API search for `"Glasgow City Improvement Trust"` with images returns **50 records** (O1101243–O1101247 and others). It also has G. W. Wilson & Co. Glasgow views (for example O1462770, "Glasgow Catherdral - From South-east", 1860–1869) and prints such as "West George Street, Glasgow" (O509971, Jules Lessore, late 19th century).

## Licence
V&A website terms (https://www.vam.ac.uk/info/va-websites-terms-conditions/):
- Non-commercial use means "any use that is not intended for or directed towards commercial advantage of monetary compensation".
- Websites and blogs: "use of Content is permitted up to 5 years from first day of publication".
- "The amount of V&A Content used must not exceed 25% of the total content used in your publication or project."
- "Images can be published in print at up to A5 size and digitally at a maximum 768 pixels along the longest side."
- "All images must be credited as follows: © Victoria and Albert Museum, London."
- API: "You will not cache or store any content returned by the V&A API for more than four weeks." "you must use the image url returned by our API rather than create a copy on your local web server". "you should make no more than 3,000 API calls per day", and "no more frequently than one request per second".

## Rights value
`link_only`. The bespoke non-commercial licence has a 5-year limit, a 25% cap and a 4-week caching limit, which conflicts with persistent storage. These are not open licences.

## Access
- REST API, verified, no key needed: `https://api.vam.ac.uk/v2/objects/search?q=...&images_exist=1`. It returns `systemNumber`, `_primaryTitle`, `_primaryDate`, `_primaryPlace` and `_images._iiif_image_base_url` (IIIF, framemark.vam.ac.uk).
- The `q_place_name` parameter did not filter as expected (record counts of 17,086–80,865 were clearly unfiltered). Use `q=` with specific phrases instead.

## Geodata
Place name only (`_primaryPlace: "Glasgow"`). Addresses are in titles.

## Dates
Free-text dates ("19th century", "1860-1869", "ca. 1872"). The Annan series shows only "19th century".

## Coverage
**Estimate: 50–150 relevant Glasgow street and building images.** That is 50 verified Improvement Trust plates, plus Wilson views and prints. Most other "Glasgow" hits are studio portraits by Glasgow photographers.

## Recommendation
**LINK-ONLY CURATED, low priority.** The metadata caching limit (4 weeks) technically applies to API content too. For permanent link-only records, store only our own title or summary and the collections.vam.ac.uk URL, gathered by hand, or re-fetch within 4 weeks.
