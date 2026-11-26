# Wikimedia Commons

- **Licence.** Per file: CC0, CC BY, CC BY-SA or PD. Read from `extmetadata.LicenseShortName`. Non-open files are skipped.
- **Rights value.** `open`, with attribution "<Artist> / Wikimedia Commons".
- **Access.** MediaWiki API with CirrusSearch `deepcat:"Glasgow in the <decade>s" nearcoord:15km,...`. It rate-limits (429), so the connector backs off and sleeps 2 s between pages.
- **Geodata.** `prop=coordinates` (needs `colimit=max`, which otherwise defaults to 10).
- **Dates.** `DateTimeOriginal`, cross-checked against the decade category. Files whose date contradicts the category are dropped.
- **Note.** Many files come from Geograph (CC BY-SA 2.0). This gives good 1950s–1990s coverage.
