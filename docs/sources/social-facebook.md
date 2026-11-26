# Facebook (groups and pages)

Assessed 2026-11-25. Scope: old-Glasgow photo groups (for example the "Lost Glasgow" community) and institutional pages (Glasgow City Archives, Glasgow Museums). This was an assessment only. No content was harvested, and no names of private individuals were recorded.

## Summary
Facebook holds a very large amount of old Glasgow material, but almost none of it can be used legitimately by an app. Meta's terms forbid automated collection without permission. The Groups API was removed in April 2024. Most photos in groups are rescans of archive, newspaper or family images that the person posting does not own the rights to. Institutional pages mostly repost images that are already in their own catalogues, and those catalogues are the better place to link to.

## Licence
- Meta Terms of Service, §3.2 (effective 4 March 2026), https://www.facebook.com/terms.php: "You may not access or collect data from our Products using automated means (without our prior permission)".
- Copyright stays with the person who posts: "You retain ownership of the intellectual property rights (things such as copyright or trademarks) in any such content". The licence users grant is to Meta only ("you grant us a non-exclusive, transferable, sub-licensable, royalty-free and worldwide licence to host, use, ..."), not to third parties.
- Real-world caution: the sister page "Lost Edinburgh" closed after a copyright dispute. It was reported that "pictures being added to the site by users who did not own the copyright" was among the causes (The Scotsman, https://www.scotsman.com/news/hit-history-website-is-a-lost-cause-after-row-over-copyright-909173). In the same article RCAHMS said "Facebook's own terms and conditions for the posting of images prevent us from posting copyright RCAHMS images."
- No open licence is offered on any group or page reviewed.

## Rights value
`link_only` at most. For group content the recommendation is nothing (d).

## Access
- **Groups API:** removed. The Graph API v19.0 changelog (https://developers.facebook.com/docs/graph-api/changelog/version19.0/) says it "Deprecated the following Groups API permissions and features" and "These permissions, features, and abilities will be removed April 22, 2024."
- **Public Pages:** the Page Public Content Access feature "allows an app access to the Pages Search API and to read public data". It "requires successful completion of the App Review process" and "is only available with business verification" (https://developers.facebook.com/docs/features-reference/page-public-content-access). A local hobby app is unlikely to qualify, and this is not worth pursuing.
- **oEmbed:** "The Facebook page post oEmbed endpoint will be deprecated", and `thumbnail_url` was removed from oEmbed responses from 3 November 2025 (https://developers.facebook.com/docs/instagram-platform/changelog).
- **Scraping:** forbidden without permission (see Licence). Many groups are private, and their content sits behind a login.

## Geodata
None in a structured form. Locations appear only in free-text captions and comments. Those would need manual reading and geocoding, which also means processing comments by private individuals.

## Dates
Free text in captions ("1960s", "c.1975"), plus the post timestamp, which records when something was posted, not when the photo was taken.

## Coverage
Probably the largest single pool of old Glasgow street photos online, in the thousands of posts across groups. Not measured, because measuring it would mean scraping. Much of it duplicates Glasgow City Archives, newspaper archives and Glasgow Museums holdings.

## Recommendation
- **Groups: (d) nothing.** There is no API and scraping is forbidden. Most images are third-party copyright, and posts contain personal details of private individuals.
- **Institutional pages (Glasgow City Archives, Glasgow Museums): (b) link-only is technically possible but not worthwhile.** Link to the institution's own catalogue record instead (already covered in `glasgow-city-archives.md`).
- Don't build any Facebook feature.
