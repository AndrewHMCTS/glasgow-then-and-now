from ingest.base import Source
from ingest.sources.curated_links import CuratedLinks
from ingest.sources.wikimedia_commons import WikimediaCommons
from ingest.sources.wikimedia_commons_located import WikimediaCommonsLocated

SOURCES: dict[str, type[Source]] = {
    CuratedLinks.name: CuratedLinks,
    WikimediaCommons.name: WikimediaCommons,
    WikimediaCommonsLocated.name: WikimediaCommonsLocated,
}
