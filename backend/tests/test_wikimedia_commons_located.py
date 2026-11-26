import copy
import json
from pathlib import Path
from typing import Any

import httpx
import pytest

from ingest.sources import SOURCES
from ingest.sources.wikimedia_commons_located import (
    MemoryGeocodeStore,
    NominatimGeocoder,
    Query,
    WikimediaCommonsLocated,
    historic_date,
    item_location,
    page_to_candidate,
    pick_nominatim,
    street_names,
)

FIXTURES = Path(__file__).parent / "fixtures"


def load(name: str) -> Any:
    return json.loads((FIXTURES / name).read_text())


ANNAN = load("wikimedia_located_search_annan.json")
OLD_CATEGORY = load("wikimedia_located_search_1880s.json")
MEDIAINFO = load("wikimedia_located_mediainfo.json")
WIKIDATA = load("wikimedia_located_wikidata.json")
NOMINATIM = load("nominatim_high_street_glasgow.json")

EXPLOSION = 106928347  # P1259 in structured data -> exact
TONTINE = 64879361  # depicts Q17567391 (Tontine building, has P625) -> depicted
HIGH_STREET = 27263776  # "Close No. 118 High Street", no SDC location -> street
PORTRAIT = 85009534  # portrait of a minister, nothing to locate it by -> skipped
OLD_SHIP_BANK = 138392177  # dated 1880, in an 1880s category
CELTIC_PARK = 114316330  # dated 2012, but filed under the 1880s -> dropped


class FakeGeocoder:
    def __init__(self, answers: dict[str, tuple[float, float]]) -> None:
        self.answers = answers
        self.calls: list[str] = []

    def __call__(self, street: str) -> tuple[float, float] | None:
        self.calls.append(street)
        return self.answers.get(street)


def commons_handler(search: dict[str, Any], calls: list[httpx.Request]) -> httpx.MockTransport:
    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        params = request.url.params
        if params.get("action") == "wbgetentities":
            source = MEDIAINFO if request.url.host == "commons.wikimedia.org" else WIKIDATA
            ids = params["ids"].split("|")
            entities = {i: source["entities"].get(i, {"id": i, "missing": ""}) for i in ids}
            return httpx.Response(200, json={"entities": entities})
        return httpx.Response(200, json=search)

    return httpx.MockTransport(handler)


def make_source(
    search: dict[str, Any] = ANNAN,
    query: Query | None = None,
    geocoder: FakeGeocoder | None = None,
    existing: set[str] | None = None,
) -> tuple[WikimediaCommonsLocated, list[httpx.Request], FakeGeocoder]:
    calls: list[httpx.Request] = []
    geocoder = geocoder or FakeGeocoder({"High Street": (55.8587266, -4.2416651)})
    source = WikimediaCommonsLocated(
        queries=[query or Query("Thomas Annan", 'deepcat:"Thomas Annan" Glasgow')],
        delay_s=0,
        client=httpx.Client(transport=commons_handler(search, calls)),
        geocoder=geocoder,
        existing_ids=existing if existing is not None else set(),
    )
    return source, calls, geocoder


def test_registered() -> None:
    assert SOURCES["wikimedia_commons_located"] is WikimediaCommonsLocated


def test_three_location_paths_and_unlocatable_skip() -> None:
    source, calls, geocoder = make_source()
    records = {int(r.source_id): r for r in source.records()}

    assert set(records) == {EXPLOSION, TONTINE, HIGH_STREET}  # the portrait is skipped
    assert records[EXPLOSION].location_precision == "exact"
    assert records[EXPLOSION].raw and records[EXPLOSION].raw["located_by"] == "P1259"
    tontine = records[TONTINE]
    assert tontine.location_precision == "depicted"
    assert (tontine.lat, tontine.lon) == (55.8618, -4.23633)  # Q17567391's P625
    high = records[HIGH_STREET]
    assert high.location_precision == "street"
    assert high.street == "High Street"
    assert (high.lat, high.lon) == (55.8587266, -4.2416651)
    assert "High Street" in geocoder.calls

    for r in records.values():
        assert r.source == "wikimedia_commons_located"
        assert r.year_end < 1950
        assert r.rights == "open" and r.image_url and r.thumb_url
        assert r.licence and r.attribution.endswith("/ Wikimedia Commons")
        assert 55.77 < r.lat < 55.95 and -4.45 < r.lon < -4.05

    # 1 search + 1 batched Commons structured-data call + 1 batched Wikidata call.
    actions = [c.url.params.get("action") for c in calls]
    assert actions == ["query", "wbgetentities", "wbgetentities"]
    assert calls[1].url.params["ids"].count("|") == 3  # all four M-ids in one call
    assert "filetype:bitmap" in calls[0].url.params["gsrsearch"]
    assert source.stats["skipped_unlocatable"] == 1


def test_unlocatable_when_geocoder_finds_nothing() -> None:
    source, _, geocoder = make_source(geocoder=FakeGeocoder({}))
    ids = {int(r.source_id) for r in source.records()}
    assert ids == {EXPLOSION, TONTINE}
    assert geocoder.calls == ["High Street"]


def test_modern_photo_in_old_category_is_dropped() -> None:
    query = Query("Glasgow in the 1880s", 'deepcat:"Glasgow in the 1880s"', (1880, 1889))
    page = next(p for p in OLD_CATEGORY["query"]["pages"] if p["pageid"] == CELTIC_PARK)
    assert page_to_candidate(page, query) is None
    old = next(p for p in OLD_CATEGORY["query"]["pages"] if p["pageid"] == OLD_SHIP_BANK)
    cand = page_to_candidate(old, query)
    assert cand is not None and (cand.date.start, cand.date.end) == (1880, 1880)

    source, calls, _ = make_source(search=OLD_CATEGORY, query=query)
    assert all(int(r.source_id) != CELTIC_PARK for r in source.records())
    if len(calls) > 1:
        assert str(CELTIC_PARK) not in calls[1].url.params["ids"]


def test_non_open_licence_is_skipped() -> None:
    search = copy.deepcopy(ANNAN)
    for page in search["query"]["pages"]:
        page["imageinfo"][0]["extmetadata"]["LicenseShortName"] = {"value": "All rights reserved"}
    source, calls, _ = make_source(search=search)
    assert list(source.records()) == []
    assert len(calls) == 1  # no structured-data lookups for files we won't keep


def test_undated_file_is_skipped() -> None:
    page = copy.deepcopy(ANNAN["query"]["pages"][0])
    page["imageinfo"][0]["extmetadata"].pop("DateTimeOriginal")
    assert page_to_candidate(page, Query("x", "x")) is None


def test_existing_wikimedia_commons_ids_are_skipped() -> None:
    source, calls, _ = make_source(existing={str(EXPLOSION), str(TONTINE)})
    ids = {int(r.source_id) for r in source.records()}
    assert ids == {HIGH_STREET}
    assert f"M{EXPLOSION}" not in calls[1].url.params["ids"]


def test_historic_date() -> None:
    assert historic_date("1871", None) is not None
    assert historic_date("1955", None) is None
    assert historic_date("1940-1960", None) is None
    assert historic_date("c.1946", None) is not None
    assert historic_date("unknown", None) is None
    assert historic_date("1871", (1880, 1889)) is None
    assert historic_date("1900", (1801, 1900)) is not None


def test_street_names() -> None:
    assert street_names("Close No. 118 High Street (-6) LACMA M.2008.40.98.6") == ["High Street"]
    assert street_names("Annan, Thomas: Die High Street") == ["High Street"]
    assert street_names("Saltmarket von der London Street") == ["Saltmarket", "London Street"]
    assert street_names("Glasgow Cross") == ["Glasgow Cross"]
    assert street_names("Buildings In High Street") == ["High Street"]
    assert street_names("Main Street, Gorbals") == []  # ambiguous within Glasgow
    assert street_names("Portret van James Buchanan Rev. James Buchanan") == []


def test_coarse_depicted_items_are_ignored() -> None:
    scotland = {
        "id": "Q22",
        "claims": {
            "P625": [
                {
                    "rank": "normal",
                    "mainsnak": {
                        "snaktype": "value",
                        "datavalue": {"value": {"latitude": 57, "longitude": -5, "precision": 1}},
                    },
                }
            ]
        },
    }
    assert item_location(scotland) is None
    assert item_location(WIKIDATA["entities"]["Q17567391"]) == (55.8618, -4.23633)


def test_pick_nominatim_requires_exact_name_and_prefers_roads() -> None:
    # The first recorded result is High Street *station*; the road is preferred.
    assert NOMINATIM[0]["category"] != "highway"
    lat, lon = pick_nominatim(NOMINATIM, "High Street") or (0.0, 0.0)
    best_road = next(i for i in NOMINATIM if i["category"] == "highway")
    assert (lat, lon) == (float(best_road["lat"]), float(best_road["lon"]))
    # Nominatim's fuzzy match ("West Princes Street" for "Princes Street") is rejected.
    west = [dict(NOMINATIM[1], name="West Princes Street", address={"city": "Glasgow"})]
    assert pick_nominatim(west, "Princes Street") is None


def test_nominatim_geocoder_is_bounded_and_cached(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("ingest.sources.wikimedia_commons_located.time.sleep", lambda _s: None)
    calls: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return httpx.Response(200, json=NOMINATIM)

    store = MemoryGeocodeStore()
    geocoder = NominatimGeocoder(httpx.Client(transport=httpx.MockTransport(handler)), store)
    first = geocoder("High Street")
    assert first is not None
    assert geocoder("High Street") == first
    assert len(calls) == 1  # second lookup served from the cache
    params = calls[0].url.params
    assert params["bounded"] == "1" and params["viewbox"] == "-4.4,55.8,-4.1,55.92"
    assert params["q"] == "High Street, Glasgow"
    assert list(store.data) == ["ingest:glasgow-bounded:high street, glasgow"]


def test_retries_after_429(monkeypatch: pytest.MonkeyPatch) -> None:
    sleeps: list[float] = []
    monkeypatch.setattr("ingest.base.time.sleep", sleeps.append)
    calls: list[httpx.Request] = []
    inner = commons_handler(ANNAN, calls)
    responses = [httpx.Response(429, headers={"Retry-After": "7"})]

    def handler(request: httpx.Request) -> httpx.Response:
        if responses:
            return responses.pop(0)
        return inner.handle_request(request)

    source = WikimediaCommonsLocated(
        queries=[Query("Thomas Annan", "x")],
        delay_s=0,
        client=httpx.Client(transport=httpx.MockTransport(handler)),
        geocoder=FakeGeocoder({}),
        existing_ids=set(),
    )
    assert len(list(source.records())) == 2
    assert sleeps == [7.0]


def test_get_with_retry_retries_timeouts(monkeypatch: pytest.MonkeyPatch) -> None:
    from ingest.base import get_with_retry

    sleeps: list[float] = []
    monkeypatch.setattr("ingest.base.time.sleep", sleeps.append)
    attempts = []

    def handler(request: httpx.Request) -> httpx.Response:
        attempts.append(request)
        if len(attempts) == 1:
            raise httpx.ReadTimeout("slow search", request=request)
        return httpx.Response(200, json={"ok": True})

    client = httpx.Client(transport=httpx.MockTransport(handler))
    assert get_with_retry(client, "https://commons.wikimedia.org/w/api.php", {}).json() == {
        "ok": True
    }
    assert len(attempts) == 2 and sleeps == [5.0]
