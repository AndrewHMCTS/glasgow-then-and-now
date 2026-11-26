from collections.abc import Iterator
from pathlib import Path

import yaml

from app.config import DATA_DIR
from ingest.base import PhotoRecord, Source
from ingest.date_parse import parse_date


class CuratedLinks(Source):
    """Hand-curated, link-only references (glasgowthenandnow.com, Glasgow City Archives)."""

    name = "curated_links"

    def __init__(self, path: Path = DATA_DIR / "curated_links.yaml") -> None:
        self.path = path

    def records(self) -> Iterator[PhotoRecord]:
        for e in yaml.safe_load(self.path.read_text())["entries"]:
            date = parse_date(str(e["date"]))
            if date is None:
                raise ValueError(f"curated entry {e['id']} has unparseable date {e['date']!r}")
            yield PhotoRecord(
                source=e["source"],
                source_id=e["id"],
                title=e["title"],
                description=e.get("description"),
                year_start=date.start,
                year_end=date.end,
                date_precision=date.precision,
                lat=e["lat"],
                lon=e["lon"],
                street=e.get("street"),
                city=e.get("city", "Glasgow"),
                page_url=e["page_url"],
                licence=e["licence"],
                attribution=e["attribution"],
                rights="link_only",
            )
