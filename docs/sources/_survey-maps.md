# Survey: historic map layers for Glasgow (2026-11-25)

## Test location
Central Glasgow is George Square, at 55.8611 N, 4.2502 W. Its tiles are z15 x=15997 y=10225, z17 x=63988 y=40903, and z20 x=511907 y=327229. The suggested tile x=16076 is about 0.6 E (southern England), which is wrong for Glasgow.

## How tiles were verified
The fetch tool does not expose HTTP headers. "Verified" means the request returned an image body that the tool identified as `image/png`, and that I viewed the tile to confirm it shows Glasgow streets. Failures were reported as explicit HTTP 404s.

## Results

| Layer | Years | Scale | Tile URL verified? | Licence | Key needed? | Recommendation |
|---|---|---|---|---|---|---|
| NLS OS Town Plan Glasgow 1857–58 (`towns/glasgow1857`) | 1857–58 | 1:500 | Yes. PNG at z17, z19, z20; z21 returns 404 | CC BY (NLS); intended for desktop/local use* | No | **Add** |
| NLS OS Town Plan Glasgow 1892–94 (`towns/glasgow1894`) | 1892–94 | 1:500 | Yes. PNG at z17 | CC BY (NLS)* | No | **Add** |
| NLS OS Six-inch 1st ed. Scotland (`os/6inchfirst`) | 1843–82 (Glasgow 1858–59) | 1:10,560 | Yes. PNG at z15 | CC BY (NLS)* | No | **Add** |
| NLS OS 25-inch Scotland South (`25_inch/scotland_1`) | 1892–1905 | 1:2,500 | Yes. PNG at z17, z18 | CC BY (NLS)* | No | **Add** |
| NLS OS 1:1,250 National Grid Ed. A (`os/scotland_1250_country`) | about 1944–1960s | 1:1,250 | Yes. PNG at z17, z20 | CC BY (NLS), out of copyright* | No | **Add** |
| NLS OS 1:1,250 National Grid Ed. B (`os/1250_B`) | about 1960s–1975 | 1:1,250 | Yes. PNG at z17, z20 | CC BY (NLS), out of copyright* | No | **Add** (partly fills the 1962+ gap) |
| NLS OS 1:2,500 National Grid singles (`scotland_2500_singles`) | 1944–1975 | 1:2,500 | Yes. PNG at z17 | CC BY (NLS)* | No | Optional (beaten by 1:1,250) |
| NLS OS 1:10,560 National Grid (`os/britain10knatgrid`) | 1949–1970 | 1:10,560 | Yes. PNG at z16 | CC BY (NLS)* | No | **Add** |
| NLS Bartholomew Half-Inch (`bartholomew_great_britain`) | 1897–1907 | 1:126,720 | Yes. PNG at z14 | CC BY (NLS)* | No | Skip (too small scale) |
| NLS 1:1,250 Ed. C, 1967–75 year layers, A_1972-4, B_1973-5 | 1967–75 | 1:1,250 | No. HTTP 404 for central Glasgow | CC BY (NLS) | No | Not usable |
| NLS OS Air Photos (`geo.nls.uk/maps/air-photos`) | 1944–50 | about 1:10,560 | No. HTTP 404 (XYZ and TMS) | CC BY | No | Not usable |
| Old geo.nls.uk town plan URLs (`geo.nls.uk/maps/towns/glasgow1857/{z}/{x}/{-y}`) | | | No. HTTP 404 (now moved to S3) | | | Do not use |
| Glasgow Post Office Directory plans (Bartholomew) | 1904–1931 | about 1:10,000 | No tile layer found | CC-BY (NLS) per sheet | No | link_only; ask NLS |
| Allmaps / IIIF | n/a | n/a | No Glasgow annotation found | Per image | No | Later (self-georeference NLS IIIF) |
| David Rumsey | n/a | small scale | No. Georeferencer returns 403 | CC BY-NC-SA 3.0 | No | Skip |
| Old Maps Online | n/a | n/a | No. Returns 403; it is a portal only | Host institution's | n/a | Skip |
| Wikimaps Warper | n/a | n/a | No suitable Glasgow map | Per Commons file | No | Skip |
| OpenHistoricalMap (vector) | features dated by tag | vector | Yes. `vtiles.openhistoricalmap.org/maps/osm/14/7998/5112.pbf` returned application/x-protobuf, 78 KB | **CC0** | No | Optional later (not raster) |

\* **NLS non-API layers, important.** From https://maps.nls.uk/guides/georeferencing/: "Re-use of these layers is intended within a desktop or local environment. If you wish you present these layers online in a public website, please use our Historic Maps API layers."
- Then & Now running locally and non-commercially fits this.
- **Before any public deployment, email maps@nls.uk.** Non-commercial use is listed as free (https://maps.nls.uk/guides/georeferencing/commercial-use).
- Required credit: "Reproduced with the permission of the National Library of Scotland", with a link to maps.nls.uk (https://maps.nls.uk/copyright.html).

## Notes for integration
- All verified NLS URLs are standard XYZ, are **PNG**, and need **no key**.
- The current rule is "highest maxzoom covering the year wins". With the windows below:
  - 1857 plan for 1857–1887.
  - 1894 plan for 1892–1899.
  - 25-inch for 1900–1914.
  - 1:1,250 A for 1944–1964.
  - 1:1,250 B for 1965–1975.
- The town plans and the 1:1,250 cover **only part of the city**. Outside their extent the map is blank, unless the frontend stacks a citywide layer (6-inch or 10k) underneath or picks a layer by bounds as well as year.
- The 1:1,250 edition year windows are **estimates**. Confirm the dates for a couple of Glasgow sheets in https://maps.nls.uk/geo/records/ before relying on them.
- Coverage after about 1975 is still missing. No open source exists for it, because those maps are still in Crown copyright.

## Ready-to-paste YAML (append under `layers:`)
```yaml
  - id: nls-glasgow-townplan-1857
    name: OS Town Plan of Glasgow, 1857–58 (1:500)
    year_start: 1857
    year_end: 1887
    url: https://mapseries-tilesets.s3.amazonaws.com/towns/glasgow1857/{z}/{x}/{y}.png
    attribution: '<a href="https://maps.nls.uk/" target="_blank" rel="noopener">Reproduced with the permission of the National Library of Scotland</a> (CC BY)'
    maxzoom: 20
  - id: nls-glasgow-townplan-1894
    name: OS Town Plan of Glasgow, 1892–94 (1:500)
    year_start: 1892
    year_end: 1899
    url: https://mapseries-tilesets.s3.amazonaws.com/towns/glasgow1894/{z}/{x}/{y}.png
    attribution: '<a href="https://maps.nls.uk/" target="_blank" rel="noopener">Reproduced with the permission of the National Library of Scotland</a> (CC BY)'
    maxzoom: 20
  - id: nls-os6inch-first-scotland
    name: OS Six-inch 1st edition, 1843–1882
    year_start: 1843
    year_end: 1884
    url: https://mapseries-tilesets.s3.amazonaws.com/os/6inchfirst/{z}/{x}/{y}.png
    attribution: '<a href="https://maps.nls.uk/" target="_blank" rel="noopener">Reproduced with the permission of the National Library of Scotland</a> (CC BY)'
    maxzoom: 16
  - id: nls-os25inch-scotland-south
    name: OS 25-inch, 1892–1905
    year_start: 1892
    year_end: 1914
    url: https://mapseries-tilesets.s3.amazonaws.com/25_inch/scotland_1/{z}/{x}/{y}.png
    attribution: '<a href="https://maps.nls.uk/" target="_blank" rel="noopener">Reproduced with the permission of the National Library of Scotland</a> (CC BY)'
    maxzoom: 18
  - id: nls-os1250-scotland-a
    name: OS 1:1,250 National Grid, Edition A
    year_start: 1944
    year_end: 1964
    url: https://mapseries-tilesets.s3.amazonaws.com/os/scotland_1250_country/{z}/{x}/{y}.png
    attribution: '<a href="https://maps.nls.uk/" target="_blank" rel="noopener">Reproduced with the permission of the National Library of Scotland</a> (CC BY)'
    maxzoom: 20
  - id: nls-os1250-scotland-b
    name: OS 1:1,250 National Grid, Edition B
    year_start: 1965
    year_end: 1975
    url: https://mapseries-tilesets.s3.amazonaws.com/os/1250_B/{z}/{x}/{y}.png
    attribution: '<a href="https://maps.nls.uk/" target="_blank" rel="noopener">Reproduced with the permission of the National Library of Scotland</a> (CC BY)'
    maxzoom: 20
  - id: nls-os10k-natgrid
    name: OS 1:10,560 National Grid, 1949–1970
    year_start: 1949
    year_end: 1970
    url: https://mapseries-tilesets.s3.amazonaws.com/os/britain10knatgrid/{z}/{x}/{y}.png
    attribution: '<a href="https://maps.nls.uk/" target="_blank" rel="noopener">Reproduced with the permission of the National Library of Scotland</a> (CC BY)'
    maxzoom: 16
  # Optional: verified, but always beaten by the 1:1,250 where both exist.
  - id: nls-os2500-scotland-singles
    name: OS 1:2,500 National Grid, 1944–1975
    year_start: 1944
    year_end: 1975
    url: https://mapseries-tilesets.s3.amazonaws.com/scotland_2500_singles/{z}/{x}/{y}.png
    attribution: '<a href="https://maps.nls.uk/" target="_blank" rel="noopener">Reproduced with the permission of the National Library of Scotland</a> (CC BY)'
    maxzoom: 18
  # Optional, not recommended: verified, but regional scale (1:126,720).
  - id: nls-bartholomew-half-inch-1897
    name: Bartholomew Half-Inch, 1897–1907
    year_start: 1897
    year_end: 1907
    url: https://mapseries-tilesets.s3.amazonaws.com/bartholomew_great_britain/{z}/{x}/{y}.png
    attribution: '<a href="https://maps.nls.uk/" target="_blank" rel="noopener">Reproduced with the permission of the National Library of Scotland</a> (CC BY)'
    maxzoom: 15
```

## Per-source files
- maps-nls-os-town-plans-glasgow.md
- maps-nls-os-six-inch-first-edition.md
- maps-nls-os-25-inch.md
- maps-nls-os-national-grid-1250-2500.md
- maps-nls-os-10k-national-grid.md
- maps-nls-bartholomew-and-post-office-plans.md
- maps-1962-1999-gap.md
- maps-allmaps-iiif.md
- maps-david-rumsey.md
- maps-old-maps-online.md
- maps-wikimaps-warper.md
- maps-openhistoricalmap.md
