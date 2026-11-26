# Pinterest (boards)

Assessed 2026-11-25. This was an assessment only.

## Summary
Many "Old Glasgow" boards exist, but almost every Pin is a re-pin of an image from elsewhere: archives, newspapers, eBay postcards or Facebook. Pinterest adds no rights and no provenance. Its terms forbid automated collection, and its API is meant for marketing tools and forbids storing data.

## Licence
- Pinterest Terms of Service (effective 12 November 2026), https://policy.pinterest.com/en/terms-of-service, §2(a): users agree "not to scrape, collect, search, copy or otherwise access data or content from Pinterest in unauthorized ways, such as by using automated means (without our express prior permission)".
- §3(a): "You retain all rights in, and are solely responsible for, the User Content you post to Pinterest." The licence in §3(b) goes to Pinterest only.
- Developer Guidelines (https://policy.pinterest.com/en/developer-guidelines): "you may not store any information accessed through any Pinterest Materials including the API." "Not create new content from Pins that can be distributed on your app or service." The acceptable-use examples cover advertising, audience, content-marketing and creative tools.

## Rights value
`link_only`. In practice we should link to the Pin's original source, not to Pinterest.

## Access
API v5 with OAuth. Approval is in tiers: apps start with Trial access, which is "best for exploring our API features", and Standard access needs a further review (https://developers.pinterest.com/docs/key-concepts/access-tiers/). Developer forums report long approval delays. The API may not be used to store content.

## Geodata
None useful. Pins have no place field. Locations are in free-text descriptions, which are often wrong.

## Dates
Free text in descriptions, if present at all.

## Coverage
Superficially high but derivative. Pinterest has no original material for Glasgow.

## Recommendation
**(d) nothing.** Where a Pin's source is identifiable, assess or link to that original source instead. Don't build a Pinterest feature.
