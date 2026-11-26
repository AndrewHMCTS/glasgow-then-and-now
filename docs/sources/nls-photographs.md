# National Library of Scotland: Digital Gallery photographs (not maps)

Assessed 2026-11-25. NLS maps are covered separately in `nls-historic-maps.md`.

## Summary
NLS has a Digital Gallery (digital.nls.uk) with a IIIF-based viewer. In 2018 it held "more than 730,000 images" (infodocket). It also has a Data Foundry (data.nls.uk) for open datasets, and an old Flickr Commons stream (2,313 photos, last upload March 2013). Glasgow photographic holdings online appear small. The main item is Thomas Annan's Glasgow closes, which NLS presents as a learning resource (https://digital.nls.uk/learning/thomas-annan-Glasgow/). Most of its photographic digitisation is Edinburgh-centred, for example A. H. Rushbrook's Edinburgh survey.

## Licence
- Rights are set per item. The NLS copyright page (https://www.nls.uk/copyright) gives these statements:
  - Public Domain Mark: "The work is not protected by copyright. Re-use is permitted, even for commercial purposes."
  - CC0: "dedicates the work to the public domain, by waiving all copyright and related rights in the work."
  - CC BY: "This permits re-use for any purpose, including commercially." "You need to attribute the original work and its creator(s) and cite the licence."
  - "No Known Copyright": "we have good cause to believe the work is not in copyright, but we cannot be certain." "Re-use with caution or conduct research into the rights holders."
  - The page also notes: "In most cases, material may be re-used without permission."
- Flickr Commons uploads are marked "No known copyright restrictions". For example, https://commons.wikimedia.org/wiki/File:4-12_East_Richmond_Street._F_63-64_(4618500818).jpg comes from https://www.flickr.com/photos/nlscotland/4618500818/. At launch in 2010, NLS described that label as meaning use for non-commercial purposes (The Scotsman / Edinburgh Reporter, 2010).

## Rights value
- Items with a Public Domain Mark, CC0 or CC BY statement: `open`, with attribution "National Library of Scotland" and the item URL.
- "No Known Copyright", Flickr "no known copyright restrictions", or unverified items: `link_only` (if in doubt).

## Access
- digital.nls.uk returned **HTTP 405** to automated fetches, for both the gallery root and the item page `digital.nls.uk/74506880`.
- data.nls.uk failed DNS resolution from our fetcher (ENOTFOUND, retried twice), so its datasets could not be verified.
- A guessed IIIF manifest URL pattern returned 404.
- No photograph dataset for Glasgow was found in the Data Foundry listings seen through search. The only photo dataset seen was "Photographs of the South Side of Edinburgh".
- In short: there is no verified API or bulk access for Glasgow photographs.

## Geodata
None structured. Locations are in titles or descriptions as street names, so they need geocoding.

## Dates
Year or circa (for example "1868", "c.1900"). Flickr items carry year dates.

## Coverage
- A Commons search for files in `Category:Images_from_National_Library_of_Scotland` mentioning Glasgow returns **19 hits**. Most are broadsides, Scotia Depicta plates and theatre bills, with almost no street photographs.
- The NLS Annan learning resource lists the 1868 plates (about 30–40) plus at least one 1899 plate.
- **Estimate: under 200 Glasgow street or building photographs online, mostly 1868–1900.**

## Recommendation
**SKIP for bulk; LINK-ONLY CURATED for the Annan learning pages.** The Annan photographs are public domain by age (Annan died in 1887), and better-licensed scans of the same plates are already on Wikimedia Commons (Rijksmuseum, Getty, Google Art Project). Get them there; see the survey's top opportunities. If the Data Foundry becomes reachable, re-check it for a Glasgow photo dataset under CC BY or PDM.
