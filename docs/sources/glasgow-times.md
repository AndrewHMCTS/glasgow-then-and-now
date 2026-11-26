# Glasgow Times (formerly Evening Times), Newsquest / Herald & Times Group

Assessed 2026-11-25. **Important caveat:** the assessment tooling could not open any page on
glasgowtimes.co.uk, heraldscotland.com or newsquest.co.uk. The search API returned
`"The following domains are not accessible to our user agent: ['glasgowtimes.co.uk']"`, and the
fetch tool refused the same domains. The Wayback Machine (web.archive.org) was also unreachable.
As a result, **the site's terms, robots.txt, RSS feed and article captions could not be quoted
directly.** Everything below comes from third-party pages and search-index metadata, and each claim
is marked as verified or unverified. Before anything is built, the user should check the items
marked UNVERIFIED in their own browser (see the checklist at the end).

## Summary
- This is a Glasgow daily, published as the Evening Times from 1876. It was renamed the Glasgow Times on 4 Dec 2019. Old `eveningtimes.co.uk` URLs return **301** to the same path on `glasgowtimes.co.uk` (verified: `https://www.eveningtimes.co.uk/lifestyle/17630424...` -> `https://www.glasgowtimes.co.uk/lifestyle/17630424...`).
- Its nostalgia output includes:
  - the "Times Past" column and galleries drawn from the Herald & Times photographic archive (for example "30 stunning photographs from the Herald and Evening Times archive");
  - "Glasgow memories" reader pieces;
  - a "Times Past" blog series written by Glasgow City Archives (Mitchell Library) archivists in partnership with the paper.
- The URL pattern is `https://www.glasgowtimes.co.uk/<section>/<numeric-id>.<slug>/`. This is the standard Newsquest platform.
- The publisher actively blocks Anthropic's automated user agents. This is a strong signal that it does not want automated or AI access. Treat the source as hand-curated, link-only.

## Licence
- **Glasgow Times terms and copyright notice: UNVERIFIED.** The site could not be fetched. Newsquest's contributor terms say Scottish titles have their own terms: "local terms apply to Publications produced by Newsquest (Herald & Times) Limited in Scotland and external contributors must check the local websites or enquire directly". Quoted via search of https://www.insurancetimes.co.uk/contributors (a mirror of the Newsquest contributor terms). No open licence of any kind was found. Assume standard newspaper terms: all rights reserved, personal non-commercial viewing only, and no reproduction of text or images.
- **Image ownership (as far as can be established):**
  - **Herald & Times archive** (staff photographs from the Herald, Evening Times and Sunday Herald). Copyright is presumably Newsquest (Herald & Times) Ltd. The archive is physically held at the Mitchell Library. Hold the Front Page (2007) reported the collection of "more than six million images" sitting at the Mitchell Library: https://www.holdthefrontpage.co.uk/2007/news/photojournalism/glasgow-press-photo-exhibition-pulls-in-the-crowds/ (summary via search; the site returned 403 to direct fetch). memories.scot (22 Aug 2014) states: "Through the Mitchell Library, we have been granted access to the Herald's vast sport image archive." https://memories.scot/news/the-herald-newspaper-photographic-archive
  - **Glasgow City Archives / Virtual Mitchell images** used in the "Times Past" partnership pieces. These are already `link_only` per project rules. Glasgow Life writes: "In partnership with the Glasgow Times, our archivists are exploring Glasgow's fascinating history." https://www.glasgowlife.org.uk/libraries/family-history/stories-and-blogs-from-the-mitchell/times-past-blogs (verified).
  - **Reader-submitted photos** ("Your memories" and "Glasgow memories"). Copyright stays with the readers, and the paper holds a publication licence only. These must not be reused and their submitters must not be recorded.
- **Hotlinking:** not stated (UNVERIFIED). Forbidden by project rules anyway for `link_only`.

## Rights value
**`link_only`.** No open licence exists. The images are third-party or publisher-owned and all rights are reserved. The publisher blocks AI crawlers.

## Access
- **API / IIIF / bulk:** none.
- **robots.txt (`https://www.glasgowtimes.co.uk/robots.txt`): UNVERIFIED.** It could not be fetched. The search API's refusal shows that Anthropic agents are blocked at the site level, which is probably a `ClaudeBot` / `anthropic-ai` disallow or a WAF rule. Whether `User-agent: *` may fetch article paths is unknown. The user must read the file in a browser before any automated access is considered.
- **RSS: UNVERIFIED. No feed URL could be confirmed.** Newsquest sites conventionally expose section feeds at `/<section>/rss/` (for example `/news/rss/`), and a nostalgia or "Times Past" feed may exist under the lifestyle or nostalgia section. This is a pattern guess, not a verified URL. Do not put it in config.
- **Picture store:** `https://newsquest.newsprints.co.uk/glasgow-herald-times/` (verified). It is a BigCommerce shop. It reports "Items 1 to 12 of 53683 total" and lists items at "Now: £9.25 - £60.00". It shows no licensing, personal or commercial use, or contact text. This is a **print sale**, not a reuse licence.
- **Auth / rate limits:** not applicable or unknown. Articles may be behind a metered paywall.

## Geodata
None structured. Street and place names appear in headlines and captions (for example "Sauchiehall Street, 1952" and "Dumbarton Road"). Entries need hand geolocation. There is no bearing information.

## Dates
- Publication date is on each article page.
- Photo dates appear in caption prose. Their precision varies: sometimes a year ("1950", "1952"), often a decade ("1960s"), sometimes no date at all. Dates should be parsed by hand into `ingest/date_parse.py`-compatible strings when curating.

## Coverage
High topical relevance. Glasgow-only coverage, weekly nostalgia output for years, with a strong street-scene focus. The volume probably runs to hundreds of nostalgia articles. The photo archive behind them holds millions of images (more than 6M per the 2007 report). None of it is reusable without a licence.

## Sample articles

Captions and credits could not be read directly (see the caveat above). The fields below come only from URLs and search-index text. Fields marked "to verify" must be checked in a browser before an entry goes into `curated_links.yaml`.

### 1. User-supplied: West End article
- **URL:** https://www.glasgowtimes.co.uk/news/25478715.fantastic-photos-old-glasgow-show-west-end-changed/
- **Title:** to verify. The slug suggests something like "Fantastic photos of old Glasgow show how West End has changed".
- **Publication date:** to verify. The article ID 25478715 places it in the 2025 range of Newsquest IDs, which is an estimate only.
- **Photo count, captions, credit lines:** **could not be retrieved.** The page is inaccessible to this agent, and no syndicated copy was found on MSN, inkl or PressReader. Nothing has been invented here. Record them by hand: for each photo, the caption as printed (place plus year or decade), and the credit ("Glasgow City Archives", "Newsquest" / "Herald and Times", or reader-supplied; do not record reader names).
- **Candidate West End pins.** These are the streets that recur in West End nostalgia galleries, for example GlasgowWorld's equivalents covering Byres Road 1977, Ashton Lane 1933 (Glasgow City Archives) and Dumbarton Road at Hayburn St 1962. Keep only those the article actually shows. Coordinates are approximate WGS84 street midpoints and need checking on the map:

  | Street / place | lat | lon |
  |---|---|---|
  | Byres Road (at Hillhead subway) | 55.8750 | -4.2928 |
  | Ashton Lane | 55.8744 | -4.2935 |
  | Great Western Road (at Botanic Gardens) | 55.8790 | -4.2895 |
  | University Avenue | 55.8722 | -4.2890 |
  | Gibson Street | 55.8732 | -4.2830 |
  | Kelvingrove Park | 55.8688 | -4.2855 |
  | Park Circus | 55.8682 | -4.2800 |
  | Dumbarton Road, Partick (at Hayburn St) | 55.8702 | -4.3050 |
  | Argyle Street, Finnieston | 55.8650 | -4.2860 |
  | Hyndland Road | 55.8770 | -4.3075 |
  | Charing Cross | 55.8650 | -4.2690 |

### 2. Times Past: Cardonald margarine works to the Scotstoun show
- **URL:** https://www.glasgowtimes.co.uk/lifestyle/17630424.times-past-from-cardonald-margarine-works-to-the-scotstoun-show/ (redirect from eveningtimes.co.uk verified)
- **Title (from slug and search index):** "Times past: from Cardonald margarine works to the Scotstoun show"
- **Date:** to verify. The ID suggests 2019.
- **Places:** Cardonald, Scotstoun. Search-index text also mentions a 1952 view of Sauchiehall Street in a "Times Past" gallery. Streets and years: to verify.
- **Credits:** to verify. Expected to be the Herald & Times archive.

### 3. Glasgow street life: 30 images that best capture the city
- **URL:** https://www.glasgowtimes.co.uk/news/16321213.glasgow-street-life-30-images-that-best-capture-the-city/ (originally eveningtimes.co.uk)
- **Title:** "Glasgow street life: 30 images that best capture the city"
- **Date:** to verify. The ID suggests 2018.
- **Coverage (search-index text):** drawn "from the Herald and Times archives". It includes Oatlands women leaving the wash house in 1950. Other streets and years: to verify.
- **Credits:** Herald and Times archive (per search text). Exact printed credits: to verify.

(A reserve sample, "30 stunning photographs from the Herald and Evening Times archive", is at https://www.eveningtimes.co.uk/news/16421373.30-stunning-photographs-from-the-herald-and-evening-times-archive-august-18/. Search text says readers can "follow the link in the pictures to buy them" via the picture store.)

## What the app can do (ranked)

**(a) Link-only curated index pinned to streets. Recommended, by hand.**
- Add entries to `backend/data/curated_links.yaml`: headline, publication date, URL, photo year or decade from the caption, and street-level coordinates. Load them with `python -m ingest curated_links`. Set `rights=link_only`, with no thumbnails and no image URLs.
- Build it **by hand**: the user reads articles in their own browser. Linking to a public URL with a factual headline is normal practice and copies no protected expression. Keep descriptions in our own words rather than pasting captions.
- **Do not build an RSS or HTML connector.** The publisher blocks Anthropic agents, and robots.txt, the terms and the RSS feed are all unverified. Reconsider only if the user confirms in a browser that (1) a nostalgia RSS feed exists, (2) robots.txt allows `User-agent: *` on it, and (3) the terms do not forbid automated access. Even then, store headline, date and link only.

**(b) Ask the Herald & Times for a licence. Worth one email.**
- The only verified channel is the picture store (https://newsquest.newsprints.co.uk/glasgow-herald-times/), which sells prints and shows no contact or licensing terms.
- The user should find the current syndication or picture-sales contact on the "Contact us" page of heraldscotland.com or glasgowtimes.co.uk (not verifiable from here).
- Because the physical archive is at the Mitchell Library, Glasgow City Archives (`archives@glasgowlife.org.uk`, from project rules) can also advise who clears rights.
- Indicative terms: none published. Print prices are £9.25 to £60 each. Expect a per-image fee, or a refusal for a free app.
- Draft email:

  > Subject: Licensing enquiry: Herald & Times archive photographs for a non-commercial Glasgow history map
  >
  > Hello, I'm building a free, non-commercial web map that shows historic Glasgow street photographs by date and location, with full credit and a link back to the Glasgow Times article.
  > Could you tell me whether Herald & Times archive images can be licensed for this use, either as low-resolution thumbnails or as full images, and what the terms and fees would be?
  > If a licence isn't possible, would you be happy for the map to list your nostalgia articles as headline-and-link entries only?
  > Please let me know the right contact if this should go to another team. Thank you.

**(c) Do nothing.** This is acceptable if (a) is judged not worth the manual effort. Wikimedia Commons and Glasgow City Archives links already cover similar ground.

## Recommendation
- Record as **`link_only`**. Do (a) by hand for a small set of high-value street galleries, starting with the user's West End article once its captions have been checked in a browser.
- Send (b) only if image display is genuinely wanted.
- Do not scrape. Do not automate access until the user has personally confirmed robots.txt, the terms and the RSS feed.

**Checklist for the user (browser):**
1. Read https://www.glasgowtimes.co.uk/robots.txt.
2. Read the "Terms and conditions" link in the site footer.
3. Look for an RSS link on the nostalgia section page.
4. For article 25478715, note the title, date, photo count, and each caption and credit.
