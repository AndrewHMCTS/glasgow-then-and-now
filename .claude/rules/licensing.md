# Licensing & scraping rules (all paths)

- Images are shown only for `rights = open` records, and their licence and attribution must always be on screen.
- `link_only` records (e.g. glasgowthenandnow.com, Glasgow City Archives / Virtual Mitchell, TheGlasgowStory) store metadata and the page URL only. Never store, proxy, hotlink or cache their image files.
- Respect robots.txt, published rate limits and site terms. Use the generic User-Agent from `ingest.base.http_client()`. Never put user personal details in requests.
- Don't scrape a site whose terms forbid it. Record it as `link_only` and note that permission can be requested (Glasgow City Archives: archives@glasgowlife.org.uk).
- Don't cache or stitch Mapillary/Google imagery beyond what their terms allow. Mapillary images are shown live with attribution.
- The chat agent's tool results never contain image or page URLs. Photos reach the user only as `[[photo:ID]]` cards rendered through `/api/photos/{id}`, which strips link_only images and carries licence and attribution.
