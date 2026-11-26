# Survey: Scottish and UK heritage institutions with Glasgow images (1850–1950)

Assessed 2026-11-25. There is one detail file per institution in this folder. Item estimates are labelled: **(v)** means verified by count query, **(e)** means an estimate from partial evidence.

## Headline
No institution in this scope offers **openly licensed, bulk-accessible Glasgow photographs**. The most valuable findings are:
1. **The HES Canmore point layer.** It is OGL, has an ArcGIS REST API and holds 10,958 (v) Glasgow site records with BNG coordinates, each linking to its trove.scot page. Use it as a gazetteer and as a link-only layer, not as a source of images.
2. **Britain from Above.** Each image has exact lat/lon, the bearing is in the title, and it covers 1927–1950s. The licence allows link-only use, plus a free "General Re-use" licence that is worth asking about.
3. **Permission targets with large Glasgow street holdings:** Glasgow Museums (the "Old Glasgow" collection), St Andrews (the Valentine archive) and Glasgow City Archives (already noted).
4. **Annan's 1868–71 Glasgow plates are public domain by age.** Rijksmuseum, Getty and Google Art Project scans are already on **Wikimedia Commons**: a search for `Annan Glasgow close` in File namespace gives 710 hits (v). They are probably not geotagged, so our geotag-only Commons ingest misses them. Their titles carry addresses ("Close, No. 118 High Street"), so they can be geocoded. This is outside this agent's scope, but it is the cheapest way to get open 1850–1900 images.

## Ranked table

| # | Institution | Est. Glasgow items | Date range | Licence | Rights value | Access | Recommendation |
|---|---|---|---|---|---|---|---|
| 1 | HES Canmore / trove.scot: site points ([hes-canmore-trove.md](hes-canmore-trove.md)) | 10,958 site records (v); images several thousand (e) | sites: all periods; images c.1860–present | Points: OGL v3. Images: per-item "Full"/"Limited" licences (personal or educational only) | `link_only` (metadata is OGL) | **API** (ArcGIS REST, no auth) and bulk zip. trove.scot returns 403 | **INGEST NOW** as gazetteer and link-only places; images LINK-ONLY CURATED |
| 2 | Britain from Above ([britain-from-above.md](britain-from-above.md)) | 300–800 (e) | 1919–1953 (Glasgow 1927–1950s) | Personal or educational free use; free "General Re-use" licence on application | `link_only` | HTML only; `/search/` robots-disallowed; image pages allowed | **LINK-ONLY CURATED** now, **ASK PERMISSION** |
| 3 | Glasgow Museums: Collections Navigator ([glasgow-museums-collections-navigator.md](glasgow-museums-collections-navigator.md)) | 1,000–5,000 (e) | c.1840–1960 | Per-image Creative Commons, **non-commercial** (some ND) | `link_only` (open only if owner accepts NC) | HTML only; search results not machine-readable | **ASK PERMISSION** (best target); LINK-ONLY CURATED meanwhile |
| 4 | Univ. of St Andrews: Valentine archive ([university-of-st-andrews-photographic.md](university-of-st-andrews-photographic.md)) | 500–2,000 (e) | c.1878–1960s | Some items "free of known copyright restrictions", supply fees may apply; postcard rights separate | `link_only` | HTML behind a cookie check | **ASK PERMISSION**; LINK-ONLY CURATED meanwhile |
| 5 | Science Museum Group ([science-museum-group.md](science-museum-group.md)) | 50–100 (e); 75 NC-licensed images for "glasgow annan" (v) | 1868–1900 | Metadata CC0 or CC BY; images CC BY-NC-SA or NC-ND; no IIIF harvesting | `link_only` (open if NC accepted) | **API** and **bulk** JSON/CSV | **LINK-ONLY CURATED** (INGEST NOW if NC accepted) |
| 6 | V&A ([va-museum.md](va-museum.md)) | 50–150 (e); 50 Improvement Trust plates (v) | 1860s–1900 | Bespoke non-commercial (768 px, 25%, 5 years, 4-week cache) | `link_only` | **API** (no key, 1 req/s, 3,000/day) | **LINK-ONLY CURATED** (low priority) |
| 7 | Univ. of Glasgow ASC ([university-of-glasgow-asc.md](university-of-glasgow-asc.md)) | under 150 online (e); 3,000+ undigitised Ashton slides | 1860–1925 | Permission to publish; Flickr all rights reserved | `link_only` | HTML; Flickr (key) | **LINK-ONLY CURATED** |
| 8 | National Galleries of Scotland ([national-galleries-of-scotland.md](national-galleries-of-scotland.md)) | 50–150 (e) | 1868–1900 | Share images "CC by NC" (snippet; site returns 403) | `link_only` | HTML only, 403 | **LINK-ONLY CURATED** (low; use Commons Annan instead) |
| 9 | NLS Digital Gallery photos ([nls-photographs.md](nls-photographs.md)) | under 200 (e); 19 Glasgow hits in NLS Commons uploads (v) | 1868–1930s | Per item: PDM, CC0, CC BY or "No Known Copyright" | `open` per item where PDM/CC0/CC BY, else `link_only` | digital.nls.uk 405; data.nls.uk DNS failure | **SKIP** bulk; LINK-ONLY CURATED for Annan pages |
| 10 | National Trust for Scotland ([national-trust-for-scotland.md](national-trust-for-scotland.md)) | under 50 (e) | early 20th century | Canmore copies "solely view ... No other use"; nts.org.uk 403 | `link_only` | HTML only, 403 | **LINK-ONLY CURATED** (3 story pages) |
| 11 | Glasgow School of Art ([glasgow-school-of-art-archives.md](glasgow-school-of-art-archives.md)) | tens to low hundreds (e), one site | c.1899–1910 | Non-commercial licence (snippet) | `link_only` | robots.txt **disallows ClaudeBot/anthropic-ai** | **SKIP** (human-curated link at most) |
| 12 | Univ. of Strathclyde ([university-of-strathclyde-archives.md](university-of-strathclyde-archives.md)) | tens (e) | 1853–1975 | Private study; permission to publish | `link_only` | AtoM HTML; Glasgow Digital Library offline | **SKIP** |
| 13 | NRS / ScotlandsPlaces ([nrs-scotlandsplaces.md](nrs-scotlandsplaces.md)) | very low for streets | 1850s on | Crown copyright, max 20 images per website | `link_only` | ScotlandsPlaces **closed 24 June 2025**; API defunct | **SKIP** |
| 14 | SCRAN ([scran.md](scran.md)) | merged into trove.scot | n/a | Education-only subscriber licence | `link_only` | redirects to trove.scot | **SKIP** (covered by #1) |
| 15 | Local history societies ([glasgow-local-history-societies.md](glasgow-local-history-societies.md)) | under 200 (e) | varies | none stated | `link_only` | HTML only | **SKIP** (occasional curated links) |

Glasgow City Archives / Virtual Mitchell is already assessed in `glasgow-city-archives.md` (`link_only`, ask permission). Its 403 response recurred on 2026-11-25.

## Permission requests worth sending
These should be sent by the project owner from their own address. Do not automate them.

1. **Glasgow Museums / Glasgow Life Photo Library**: photolibraryenquiries@glasgowlife.org.uk (tel. 0141 276 9452). Ask:
   - (a) Can a non-commercial, free, local map app display Collections Navigator low-resolution CC-licensed images (thumbnail plus link back), showing each image's stated CC licence and credit?
   - (b) Could you supply a metadata export (object number, title, date, place or address, image URL, licence) for Old Glasgow (OG.*) photographs and topographical paintings dated 1850–1950?
   - (c) What attribution wording do you prefer?
   General collection queries go to museums@glasgowlife.org.uk.
2. **University of St Andrews Libraries & Museums (Photographic Collections)**: use the contact on the collections site or special-collections@st-andrews.ac.uk (address unverified; confirm it on the site). Ask:
   - (a) For a metadata export of Glasgow items in the Valentine and other topographical collections (title, date, negative number, URL, rights).
   - (b) Whether items marked free of known copyright restrictions may be shown as thumbnails with the credit "Image courtesy of University of St Andrews Libraries and Museums".
3. **Historic Environment Scotland (trove.scot and Britain from Above)**: trove@hes.scot, or the archives team web form (tel. 0131 651 6872). Ask:
   - (a) Does the free "General Re-use" licence (BfA "buy images" page) cover a small non-commercial web map showing watermarked or low-resolution thumbnails of SPW/SAW Glasgow obliques, with attribution and a return link?
   - (b) Is there a metadata export of BfA image records (reference, date, lat/lon, title), since `/search/` is robots-disallowed?
   - (c) The same question for trove.scot Glasgow images whose licence is HES-owned ("Crown Copyright: HES").
4. **Glasgow City Archives** (already listed in `glasgow-city-archives.md`): archives@glasgowlife.org.uk. Ask for a data partnership covering Virtual Mitchell metadata and thumbnails.
5. **Optional: University of Glasgow ASC**, library-asc@glasgow.ac.uk. Ask whether the Ashton lantern slides (1890–1925) are planned for digitisation, and whether the Flickr "Glasgow Photographic Association Album" may be shown as thumbnails with credit.

## Decision needed from the project owner
Several sources (Glasgow Museums, SMG, NGS) use **CC BY-NC(-SA/-ND)**. If Then & Now is and will remain non-commercial, these could be stored as `open` with their exact licence string, provided `PhotoRecord` accepts NC licences and ND images are shown unmodified. This survey defaults them to `link_only` until the owner decides.
