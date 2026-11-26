import json
from pathlib import Path

import httpx

from ingest.sources.wikimedia_commons import WikimediaCommons, page_to_record

FIXTURE = json.loads((Path(__file__).parent / "fixtures" / "wikimedia_1960s.json").read_text())


def make_source() -> tuple[WikimediaCommons, list[httpx.Request]]:
    calls: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return httpx.Response(200, json=FIXTURE)

    client = httpx.Client(transport=httpx.MockTransport(handler))
    return WikimediaCommons(decades=[1960], delay_s=0, client=client), calls


def test_records_filters_modern_photos_in_decade_category() -> None:
    source, calls = make_source()
    records = list(source.records())
    titles = [r.title for r in records]
    assert len(calls) == 1
    assert 'deepcat:"Glasgow in the 1960s"' in calls[0].url.params["gsrsearch"]
    # Two fixture files are dated 2014/2024 despite their 1960s category: both are dropped.
    assert not any("Cheapside" in t for t in titles)
    assert len(records) == 4
    for r in records:
        assert 1960 <= r.year_start <= r.year_end <= 1969
        assert r.rights == "open"
        assert r.licence.startswith("CC BY")
        assert r.attribution.endswith("/ Wikimedia Commons")
        assert r.thumb_url and r.page_url.startswith("https://commons.wikimedia.org/")
        assert 55.7 < r.lat < 56.0 and -4.5 < r.lon < -4.0


def test_undated_file_falls_back_to_decade() -> None:
    page = json.loads(json.dumps(FIXTURE["query"]["pages"][0]))
    page["imageinfo"][0]["extmetadata"].pop("DateTimeOriginal", None)
    record = page_to_record(page, 1960, "Glasgow")
    assert record is not None
    assert (record.year_start, record.year_end, record.date_precision) == (1960, 1969, "decade")


def test_non_open_licence_is_skipped() -> None:
    page = json.loads(json.dumps(FIXTURE["query"]["pages"][0]))
    page["imageinfo"][0]["extmetadata"]["LicenseShortName"] = {"value": "Fair use"}
    assert page_to_record(page, 1960, "Glasgow") is None


def test_ungeotagged_file_is_skipped() -> None:
    page = json.loads(json.dumps(FIXTURE["query"]["pages"][0]))
    page.pop("coordinates")
    assert page_to_record(page, 1960, "Glasgow") is None


def test_retries_after_429(monkeypatch) -> None:  # type: ignore[no-untyped-def]
    monkeypatch.setattr("ingest.base.time.sleep", lambda _s: None)
    responses = [
        httpx.Response(429, headers={"Retry-After": "1"}),
        httpx.Response(200, json=FIXTURE),
    ]

    def handler(request: httpx.Request) -> httpx.Response:
        return responses.pop(0)

    client = httpx.Client(transport=httpx.MockTransport(handler))
    source = WikimediaCommons(decades=[1960], delay_s=0, client=client)
    assert len(list(source.records())) == 4
