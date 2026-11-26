from ingest.base import PhotoRecord
from ingest.sources.curated_links import CuratedLinks


def test_curated_links_are_link_only_and_dated() -> None:
    records = list(CuratedLinks().records())
    assert records
    for r in records:
        assert r.rights == "link_only"
        assert r.image_url is None and r.thumb_url is None
        assert r.year_start <= r.year_end
        assert r.page_url.startswith("https://")
    castle = next(r for r in records if r.source_id == "gtn-forgotten-castle")
    assert (castle.year_start, castle.year_end) == (1101, 1792)


def test_link_only_record_drops_image_urls() -> None:
    r = PhotoRecord(
        source="x",
        source_id="1",
        title="t",
        year_start=1900,
        year_end=1900,
        date_precision="year",
        lat=55.86,
        lon=-4.25,
        page_url="https://example.org",
        licence="All rights reserved",
        attribution="x",
        rights="link_only",
        image_url="https://example.org/a.jpg",
        thumb_url="https://example.org/a_t.jpg",
    )
    assert r.image_url is None and r.thumb_url is None
