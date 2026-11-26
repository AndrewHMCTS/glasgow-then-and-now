# Glasgow Museums: Collections Navigator and the Glasgow Life Photo Library

Assessed 2026-11-25.

## Summary
Collections Navigator (https://collections.glasgowmuseums.com/) is Glasgow Museums' online catalogue. It "now includes over a million objects" and its data comes from "Glasgow Museums' internal collections database" (https://collections.glasgowmuseums.com/website.html). The People's Palace holds the "Old Glasgow" (OG.*) collection of city photographs, paintings and prints. One example is the photo library gallery "Glasgow 1955: Through the Lens" (71 images, refs `OG.1955.*`, https://csgimages.org.uk/collections/Glasgow%201955:%20Through%20the%20Lens.html), which sits just outside the 1850–1950 window. Paintings such as Art UK's "Gorbals Street and Bedford Row with the 'Rob Roy' Tavern" and "Old Glasgow Bridge" are also Glasgow Life works.

## Licence
- Navigator help (https://collections.glasgowmuseums.com/hints.html): "We have assigned a Creative Commons licence to the images on the website where we have permission to do so." "These images may be used for non-commercial purposes." "Each image will have details of the licence and where you can find further information."
- The CC variant is set per image. One Glasgow Museums image seen elsewhere (contemporaryartsociety.org) was CC BY-NC-ND.
- Photo Library (https://csgimages.org.uk/page/About%20Us.html): "If an image is only available at low resolution, it will be available for research and other non-commercial purposes" "through our Collections Navigator site under a Creative Commons licence." The photo library gallery pages say "Text and images © 2018 Glasgow Life".
- Commercial use: photolibraryenquiries@glasgowlife.org.uk (https://www.glasgowlife.org.uk/museums/collections/copyright-and-reproduction).

## Rights value
`link_only` by default. The images are CC NonCommercial, and probably NoDerivatives in many cases. If the project owner confirms Then & Now is and will stay non-commercial, and `PhotoRecord` can carry CC BY-NC(-ND/-SA) licence strings, individual records whose licence is shown could become `open`. That is a project decision, not something this survey can settle, so until then they stay `link_only`.

## Access
- HTML only. No API, IIIF or bulk download is mentioned anywhere on the site.
- robots.txt (https://collections.glasgowmuseums.com/robots.txt) is `User-agent: * / Disallow: /js/`, so crawling is not forbidden.
- A keyword search URL (`/mwebcgi/mweb.exe?request=ks&ks=George+Square`) returned a page with only the title "Glasgow Museums | Online Collections" and no results to our fetcher. Results are probably rendered client-side or session-dependent, so automated harvest is impractical without a data agreement.
- csgimages.org.uk (Photo Library) is a commercial sales site.

## Geodata
None structured as far as could be verified. Expect titles such as "Argyle Street looking east from St Enoch Square", which give a street or address and need geocoding.

## Dates
Free text (year, circa or range). Accession numbers encode the acquisition year, not the photo date.

## Coverage
Not verifiable automatically. The "Old Glasgow" collection is one of the largest Glasgow-specific image holdings outside the City Archives.
**Estimate: 1,000–5,000 Glasgow street and building photographs, prints and paintings, c.1840–1960.** This is unverified and based on collection scale and the OG prefix.

## Recommendation
**ASK PERMISSION, which is the strongest permission target in this survey.** Ask for:
- a metadata export of OG-collection photographs and topographical paintings (title, date, place, image URL, licence), and
- confirmation that showing Navigator low-resolution CC-licensed images in a non-commercial map app, with the per-image licence and credit, is acceptable.

In the meantime, use **LINK-ONLY CURATED** for hand-picked Navigator records.
