# Instagram (accounts posting old Glasgow photos)

Assessed 2026-11-25. This was an assessment only. No accounts were enumerated, and no personal details were recorded.

## Summary
Several hobby and institutional accounts post old Glasgow images. Instagram's terms forbid automated collection, the consumer read API is gone, and the oEmbed endpoint may be used only to show a live embed in the front end. The photos are mostly reposts of third-party material.

## Licence
- Instagram Terms of Use (https://help.instagram.com/581066165581870) list among the things users can't do: "You can't attempt to create accounts or access or collect information in unauthorized ways", which "includes creating accounts or collecting information in an automated way without our express permission." The live terms page could not be fetched by an automated client, so this wording was confirmed through search snippets of the official page and an archived copy. Instagram's help page on scraping (https://help.instagram.com/740480200552298) treats scraping as this kind of violation.
- Users retain copyright and license only Meta. No open licence is offered.

## Rights value
`link_only`.

## Access
- **Instagram Basic Display API:** shut down on 4 December 2024 (https://developers.facebook.com/blog/post/2024/09/04/update-on-instagram-basic-display-api). The remaining Instagram API with Instagram Login only accesses accounts the app's own users have connected.
- **oEmbed** (https://developers.facebook.com/docs/instagram-platform/oembed): via `GET /instagram_oembed` on graph.facebook.com, with "Meta oEmbed Read" app access and a rate limit of 1,000 requests per hour. Terms on that page: it is for embedding content only and "It is not to be used for any other purpose". "Consuming, manipulating, extracting, or persisting the metadata and content" is prohibited. Since 3 November 2025, `thumbnail_url` and `author_name` are no longer returned (https://developers.facebook.com/docs/instagram-platform/changelog).
- An embed can still be shown with Instagram's own client-side embed snippet, without storing anything.

## Geodata
Some posts have a user-chosen location tag (often just "Glasgow, United Kingdom"). We may not extract it through oEmbed. Otherwise the only location information is street names in captions.

## Dates
Free text in captions. The post date is the upload date.

## Coverage
Low to moderate. There are a handful of accounts with a few hundred to a few thousand posts, with heavy overlap with archive and newspaper images. Not measured.

## Recommendation
- **(b) Curated link-only pointers** to a few posts by institutional accounts, entered by hand. This adds little value over linking to the archive record.
- **(c) Official embed is technically allowed** (live front-end display only, nothing persisted). It isn't recommended: it loads Meta tracking scripts into the app, and embeds break when posts are deleted.
- No ingestion and no scraping. Don't build an Instagram feature.
