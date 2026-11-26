# X / Twitter

Assessed 2026-11-25. This was an assessment only.

## Summary
Some accounts post old Glasgow photos (heritage hobby accounts and occasional institutional posts). Since 2023, X forbids scraping, and all API reads are paid. The posted images are mostly reposts of third-party archive or press photos, with no licence.

## Licence
- X Terms of Service (https://x.com/en/tos; the live page returned HTTP 402 to our automated fetch): "crawling or scraping the Services in any form, for any purpose without our prior written consent is expressly prohibited". This clause was added in the September 2023 terms, as reported by TechCrunch (https://techcrunch.com/2023/09/08/x-updates-its-terms-to-ban-crawling-and-scraping).
- X Developer Agreement and Guidelines (https://docs.x.com/developer-guidelines): "Non-API automation (scraping, browser automation) results in permanent suspension." "Don't display X Content in iframes. Use official embeds or render directly." "Remove content within 24 hours if deleted on X."
- Users retain copyright in their posts. X grants no open licence to third parties.

## Rights value
`link_only`.

## Access
- API pricing (https://docs.x.com/x-api/getting-started/pricing.md): "pay-per-usage", with "No subscriptions". Posts: Read costs "$0.005 per resource". There is no free read tier. Plans are "capped at 3 million Post reads per monthly billing cycle." Legacy Basic and Pro plans are closed to new sign-ups.
- Official embedded posts (publish.x.com) are permitted.
- Deletion compliance: stored X content must be deleted within 24 hours of a deletion request.

## Geodata
Rare. X removed precise geotagging of posts in 2019. The only location information is place names in the text.

## Dates
Free text in the post. The post timestamp is the upload time.

## Coverage
Low. Posts are scattered and hard to discover without paid search. Not measured.

## Recommendation
**(d) nothing.** Paid API reads, a scraping ban and unlicensed images give us nothing we could display. If a specific institutional post is ever worth citing, link to the institution's catalogue record instead. Don't build an X feature.
