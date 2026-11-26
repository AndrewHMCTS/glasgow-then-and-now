# Reddit (r/glasgow, r/OldSchoolCool)

Assessed 2026-11-25. This was an assessment only. No usernames or personal details were recorded. Reddit's own policy pages refused our automated client, so the quotes below come from archived copies, regulator filings and search snippets of the official pages. Check them against the live pages before relying on them.

## Summary
r/glasgow regularly has "old photo of X street" posts. r/OldSchoolCool is mostly personal and family photos of private individuals, which is out of scope on privacy grounds. Reddit's API is gated and limited to non-commercial use, robots.txt blocks general crawlers, and the images carry no licence for third parties.

## Licence
- Reddit User Agreement (https://redditinc.com/policies/user-agreement): users keep ownership of their content ("you retain any ownership rights you have in Your Content", from an archived copy at https://webarchive.library.unt.edu/web/20191121210518/https://www.reddit.com/help/useragreement) and grant Reddit, not third parties, a broad licence. The current version is "Last Revised August 16, 2024", effective 16 September 2024, according to the California AG filing (https://oag.ca.gov/sites/default/files/Reddit%2C%20Inc.%20-%20AB%20587%20Terms%20of%20Service%20Report%20%28H1%202024%29.pdf/Reddit%2C%20Inc.%20-%20AB%20587%20Terms%20of%20Service%20Report%20%28H1%202024%29.pdf).
- Images in r/glasgow are typically scans of archive, newspaper or postcard material, or family photos, so the poster is frequently not the rights holder.
- Responsible Builder Policy (announced on r/redditdev on 11 November 2025; https://support.reddithelp.com/hc/articles/42728983564564, quoted via search snippet): "you must request access and get explicit approval before accessing any Reddit data through our API". The policy also says Reddit data must not be sold, licensed, shared or otherwise commercialised without express written approval.

## Rights value
`link_only`.

## Access
- Data API: OAuth is required. The free tier allows 100 queries per minute per OAuth client ID and is for non-commercial use only. This figure is from Reddit's Data API wiki (https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki), which returned 403 to our fetch, and secondary sources agree on it. New OAuth tokens need manual approval under the Responsible Builder Policy.
- robots.txt: since July 2024 Reddit blocks general crawlers, with only named partners excepted (https://www.theregister.com/2024/06/27/reddit_ai_info, https://searchengineland.com/microsoft-confirms-reddit-blocked-bing-search-444385). Our fetch of reddit.com/robots.txt was itself blocked.
- API users must remove content that users delete.

## Geodata
None in a structured form. Street names appear in titles and comments.

## Dates
Free text in titles ("Argyle St, 1958"). The post timestamp is the upload time.

## Coverage
Low to moderate for r/glasgow: a steady trickle of old-photo posts, mostly reposts of Glasgow City Archives, Glasgow Museums or newspaper images. r/OldSchoolCool has negligible street-scene coverage of Glasgow.

## Recommendation
**(d) nothing.** Even a link-only pointer would usually point at a repost of an archive image we can link to directly. r/OldSchoolCool is mostly photos of private individuals and must not be used. Don't build a Reddit feature.
