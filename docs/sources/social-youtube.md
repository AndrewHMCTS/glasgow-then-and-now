# YouTube (archive film of Glasgow)

Assessed 2026-11-25. This was an assessment only.

## Summary
YouTube hosts a lot of archive film of Glasgow. The main channels are British Pathé (about 85,000 newsreels uploaded in 2014), a National Library of Scotland presence (first reported in 2008, current status unconfirmed) and many re-uploads by hobbyists. YouTube's terms allow showing videos through the official embeddable player. That makes curated, place-pinned embeds a legitimate feature, as long as we pin to uploads by the rights holder (Pathé or an official archive channel), not to hobby re-uploads.

## Licence
- YouTube Terms of Service (effective 17 March 2025), https://www.youtube.com/static?template=terms. Users may not "access the Service using any automated means (such as robots, botnets or scrapers) except: (a) in the case of public search engines, in accordance with YouTube's robots.txt file" (plus prior written permission or applicable law). Also: "You may also show YouTube videos through the embeddable YouTube player."
- The creator licence to other users applies "only as enabled by a feature of the Service", which covers embedding and nothing more.
- YouTube API Services Developer Policies (https://developers.google.com/youtube/terms/developer-policies): stored API data must be deleted or refreshed "After 30 calendar days". Apps must not "modify, build upon, or block any portion or functionality of a YouTube player" and "must not remove, obscure, alter, or disable any links that appear in YouTube players".
- British Pathé: in 2014 the archive was uploaded "to allow students, teachers and journalists to view, share and embed" the films (https://www.openculture.com/2014/04/free-british-pathe-puts-over-85000-historical-films-on-youtube.html). Copyright stays with British Pathé. Any reuse beyond the embed needs a licence (licensing@britishpathe.com).
- The video itself is never open. Uploaders can turn off embedding for individual videos.

## Rights value
`link_only`, with an official YouTube player embed shown live. We must never download, store or proxy the video or its thumbnails beyond the 30-day API cache rule.

## Access
- YouTube Data API v3 needs a Google Cloud API key, with a daily quota set by the project. `search.list` supports `channelId`, `location` and `locationRadius`. `location` "restricts a search to videos" that have a recording location within the circle. Few archive uploads set a recording location, so this filter is of limited use.
- Embedding: the standard iframe player (`youtube-nocookie.com` for a privacy-enhanced mode).
- Scraping YouTube pages is forbidden.

## Geodata
Rarely structured. Place names appear in titles and descriptions ("Glasgow Trams 1962"). A pin would be our own hand-chosen location, not data from the source. Pathé descriptions sometimes include detailed shot lists that name streets.

## Dates
Pathé uploads usually give a year in the title or description (for example "(1938)"). Hobby uploads are free text and unreliable.

## Coverage
Good for headline events: trams, the Empire Exhibition of 1938, shipyards, the Clyde, slum clearance, the Glasgow Fair. It's thin for ordinary street-by-street views. Probably tens to low hundreds of relevant official uploads. Not counted.

## Recommendation
**(c) Embed via the official player, as curated link-only entries.** Add to `curated_links.yaml`, or a sibling `curated_films.yaml`, entries with the video ID, the channel (rights holder), a hand-assigned location and year, and a link to the YouTube page. Load the player only when the user clicks, and use youtube-nocookie. Only pin uploads from rights holders (British Pathé, NLS, BFI and so on). Don't bulk-ingest through the API. If the Data API is ever used to check that an embed is still live, respect the 30-day refresh rule.
