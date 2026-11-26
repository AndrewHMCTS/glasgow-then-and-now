# NLS Moving Image Archive (formerly the Scottish Screen Archive)

Assessed 2026-11-25. This was an assessment only. Our automated client could not open movingimage.nls.uk pages (HTTP 405) or data.nls.uk (DNS failure at the time), so record-level details come from search-engine snippets of those pages and from nls.uk policy pages.

## Summary
This is Scotland's national film archive, based at Kelvin Hall in Glasgow. Its catalogue at https://movingimage.nls.uk/ has a web page for each film, and the NLS site says visitors can "watch over 3,000 clips and full-length films" (https://Www.nls.uk/collections/moving-image-archive). Many films are of Glasgow, for example "GLASGOW 1938" (https://movingimage.nls.uk/film/1332), "GLASGOW GETS TO WORK" (https://movingimage.nls.uk/film/3246) and "GLASGOW 'DISCARDS'" (https://movingimage.nls.uk/film/1484). Some are marked "Full length video - onsite only" or "This video is not available to view remotely". The catalogue **metadata** is published as a bulk dataset on the NLS Data Foundry.

## Licence
- **Films:** each film is either owned by NLS or licensed to it by third-party copyright owners. Reuse: "we'll ask you to complete a content licence to use the material". For online reuse, "The material is only licensed when it is repurposed into a new piece of work" and "No standalone clips are permitted" (https://nls.uk/collections/moving-image-archive/using-footage). Moving-image reuse attracts licensing fees (https://www.nls.uk/copyright/).
- **Metadata:** the Data Foundry "Moving Image Archive" dataset, version 3 (21,254 records, published 2024, DOI 10.34812/ax38-nr03, https://data.nls.uk/?p=3543), is described as free of known copyright restrictions, and the version 1 and 2 pages tag it as public domain. NLS policy is that "Metadata and enrichments are normally available under CC0 or CC BY" (https://www.nls.uk/copyright/). The exact rights statement on the dataset still needs confirming when data.nls.uk is reachable.
- **Embedding:** no public embed or iframe code was found on film pages. The related Scotland on Screen education site (now redirected to screen.scot) said that "under no circumstances may subscribers to this website share or provide access to the still images, moving images and sound on this website to non-subscribers" (https://scotlandonscreen.org.uk/node/47).

## Rights value
- Film media: `link_only` (outbound link to the film's catalogue page).
- Catalogue metadata (title, year, place names, shot list summary): may be stored, because it is published as open data. Record it on a `link_only` record with attribution to the National Library of Scotland.

## Access
- Bulk metadata: Data Foundry downloads in MARC XML and Dublin Core XML (16.8 MB zipped, 112 MB unzipped). Previous versions are also available (https://data.nls.uk/?p=318). An NLS fellowship notebook shows data extraction from this dataset (https://nbviewer.org/github/NLS-Digital-Scholarship/nls-fellowship-2022-23/blob/master/notebooks/MovingImageArchive-DataExtraction.ipynb).
- Film pages follow the pattern `https://movingimage.nls.uk/film/<4-digit ref>`, so they can be linked directly from a reference number in the metadata.
- There is no API. HTML scraping is unnecessary because the dump exists. Our client got HTTP 405 from the site, so don't crawl it.
- Contact for embedding or licensing: movingimage@nls.uk (institutional address).

## Geodata
No coordinates are known. Records carry place names in titles, subjects and shot lists (for example Ibrox Stadium, Kelvingrove Museum, the Empire Exhibition grounds at Bellahouston). These would need geocoding by place name, at about district or landmark precision, not street level. This is unverified against the dump because of the outage. Check `dc:coverage` and `dc:subject` and MARC 651/518 when the dump is downloaded.

## Dates
A year per record (for example 1938), sometimes "c." or a range. Year precision maps cleanly to our decade filter.

## Coverage
High for Glasgow among film sources. The NLS's Glasgow themed package covers "films about the city from 1902 to 1985", and the catalogue holds tens of thousands of records. Probably several hundred Glasgow titles, of which only some are viewable remotely. Estimated, not counted.

## Recommendation
- **(b) Link-only, geocoded film pointers built from the open metadata dump.** This is the most promising film source in the social and community survey. A small one-off ingest of the Data Foundry XML (not a crawl) could filter Glasgow records, geocode place names to landmark or district level, and store title, year, place, a short description and the `movingimage.nls.uk/film/<ref>` URL as `link_only`. Flag "onsite only" titles.
- **(c) Embedding is not currently available.** Ask movingimage@nls.uk whether an official embed is offered or planned. Until then, link out to the catalogue page.
- Confirm the dataset's rights statement before building anything.
