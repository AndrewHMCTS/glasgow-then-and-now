# Scottish newspapers with nostalgia galleries (short form)

Assessed 2026-11-25. heraldscotland.com, dailyrecord.co.uk and glasgowlive.co.uk all **refused
access to this agent's tools**. Their terms and robots.txt could not be quoted, so those points are
UNVERIFIED and the user should check them in a browser. The full Glasgow Times assessment is in
`glasgow-times.md`.

## Summary
These are commercial news sites that run regular "old Glasgow" photo galleries. None publishes
under an open licence. All are `link_only` at best, and the useful path is a small hand-curated
link index.

## Licence
- No open licence was found for any of them (UNVERIFIED; all rights reserved assumed).
- For Mirrorpix (Reach plc's picture archive), its site says it is "Britain's largest and most comprehensive press photographic collection". Images are "available free to all for any non-commercial use" only as SmartFrame embeds. Commercial licensing goes through the desk. Mirrorpix is a trading name of MGN Ltd, a Reach plc company. https://www.mirrorpix.com/ (verified). The page does not name the Daily Record.

## Rights value
`link_only` for all three.

## Access
HTML only. All three block this agent's user agent. No RSS was verified. Reach sites conventionally offer `?service=rss` feeds, but this is a pattern guess and is UNVERIFIED.

## Geodata
Street names appear in headlines and captions only. There are no coordinates or bearings.

## Dates
Caption prose gives a year or decade. The article publication date is on the page.

## Coverage
High for Glasgow street scenes, but heavily recycled. Many galleries reuse Glasgow City Archives images, which are already `link_only` and directly sourceable.

## Verdicts

**The Herald (heraldscotland.com, Newsquest / Herald & Times).**
- This is the Glasgow Times's sister title. It shares the same Herald & Times photographic archive (held at the Mitchell Library) and the same Newsquest platform.
- Its nostalgia material is mostly long-form: Herald Magazine pieces and "Those were the days"-style features. It has fewer street galleries than the Glasgow Times.
- The same Scottish "local terms" apply, the site blocks Anthropic agents, and image licensing would go through the same Herald & Times picture sales. The 2023 "Herald Picture Agency" serves PR commissions, not archive licensing (https://www.inpublishing.co.uk/articles/herald-picture-agency-offers-access-to-talent-22283).
- Verdict: `link_only`. Handle it together with the Glasgow Times. Hand-curate only exceptional street features. No connector.

**Daily Record (dailyrecord.co.uk, Reach plc).**
- It runs occasional "nostalgic pictures" galleries, for example Glasgow Central Station in the 1900s, cited at https://railscot.co.uk/news/25/345.
- Photos are often credited to Mirrorpix, Glasgow City Archives or agencies.
- Its archive is commercially licensed via Mirrorpix (desk@mirrorpix.com, per mirrorpix.com). Free use is limited to SmartFrame embeds, which would mean third-party scripts and tracking in the app and probably conflict with "never hotlink".
- Verdict: `link_only`. The priority is low because its Glasgow-specific nostalgia volume is modest. A Mirrorpix enquiry is only worthwhile if paid licensing is ever on the table.

**Glasgow Live (glasgowlive.co.uk, Reach plc).**
- It has the highest volume of Glasgow nostalgia: frequent "Lost Glasgow" and "old Glasgow" galleries, often built from Glasgow City Archives / Virtual Mitchell images, reader or Facebook-group photos, and Mirrorpix.
- Images are mostly third-party, so Glasgow Live cannot license what it does not own.
- The better approach is to trace the underlying Glasgow City Archives image and link to that (already `link_only`) rather than the article.
- Verdict: `link_only`. Use it as a discovery aid when hand-curating. Do not ingest it, and do not record reader names.

## Recommendation
Do not build connectors for any of these. If wanted, add a few hand-picked street galleries to
`backend/data/curated_links.yaml` as `link_only`, preferring the original archive record (Glasgow
City Archives) where a gallery credits it. The user should verify each site's robots.txt and terms in
a browser before any automated access is considered.
