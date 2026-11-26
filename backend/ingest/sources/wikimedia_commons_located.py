"""Wikimedia Commons: historic (pre-1950) Glasgow files that have no geotag.

Most genuinely old Glasgow photos on Commons (e.g. Thomas Annan's "Old Closes and Streets of
Glasgow", 1868-71) carry no coordinates, so `wikimedia_commons` never sees them. This source
searches Glasgow history categories and the Annan category, keeps openly licensed files whose
own date is before 1950 (and agrees with the category's period), and locates each one in order:

1. Commons structured data on the file (M-id): P1259 (point of view), then P625.  -> "exact"
2. A depicted Wikidata item (P180) with its own P625.                             -> "depicted"
3. A Glasgow street/place name in the title or description, geocoded with
   Nominatim restricted to Glasgow and matched by exact name.                     -> "street"

Files that can't be located are skipped; coordinates are never invented.

Politeness: every request goes through `get_with_retry` (backs off on 429, honours Retry-After),
Wikimedia requests are spaced at least `delay_s` (2 s) apart, structured-data lookups are batched
50 ids per call, and Nominatim is called at most once per second with results cached in
`geocode_cache`.
"""

import re
import sys
import time
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from typing import Any, Protocol

import httpx
from sqlalchemy import Engine, select
from sqlalchemy.orm import Session

from ingest.base import PhotoRecord, Source, get_with_retry, http_client
from ingest.date_parse import DateRange, parse_date
from ingest.sources.wikimedia_commons import OPEN_LICENCE, meta, strip_html

COMMONS_API = "https://commons.wikimedia.org/w/api.php"
WIKIDATA_API = "https://www.wikidata.org/w/api.php"
NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"

HISTORIC_BEFORE = 1950
BATCH = 50  # wbgetentities accepts at most 50 ids per call
# Nominatim viewbox (w, s, e, n) and the area every accepted coordinate must fall in.
GLASGOW_VIEWBOX = (-4.40, 55.80, -4.10, 55.92)
GLASGOW_AREA = (-4.45, 55.77, -4.05, 55.95)
# Depicted items too coarse to place a photo: Glasgow, Scotland, UK, Great Britain, River Clyde.
COARSE_ITEMS = {"Q4093", "Q22", "Q145", "Q23666", "Q19714"}
# ...and classes of items that are too big to locate a photo by (city, country, river, region).
COARSE_CLASSES = {"Q515", "Q1549591", "Q6256", "Q3624078", "Q4022", "Q15060255", "Q3336843"}
MAX_COORD_PRECISION_DEG = 0.01  # reject item coordinates coarser than ~1 km


@dataclass(frozen=True)
class Query:
    label: str
    search: str
    # The period the category stands for; the file's own date must overlap it.
    window: tuple[int, int] | None = None


def default_queries() -> list[Query]:
    decades = [
        Query(f"Glasgow in the {d}s", f'deepcat:"Glasgow in the {d}s"', (d, d + 9))
        for d in range(1850, 1950, 10)
    ]
    return [
        *decades,
        Query("Glasgow in the 19th century", 'deepcat:"Glasgow in the 19th century"', (1801, 1900)),
        Query("Thomas Annan", 'deepcat:"Thomas Annan" Glasgow', None),
    ]


# ---------------------------------------------------------------------------------------------
# Pure helpers


def in_area(lat: float, lon: float, area: tuple[float, float, float, float] = GLASGOW_AREA) -> bool:
    w, s, e, n = area
    return w <= lon <= e and s <= lat <= n


def historic_date(raw: str | None, window: tuple[int, int] | None) -> DateRange | None:
    """The file's own date if it is parseable, before 1950 and consistent with the category."""
    date = parse_date(raw)
    if date is None:
        return None
    # Allow "c.1946" (1941-1951) but not ranges/years reaching 1950 or later.
    circa_before = date.precision == "circa" and (date.start + date.end) // 2 < HISTORIC_BEFORE
    if date.end >= HISTORIC_BEFORE and not circa_before:
        return None
    if window and not (date.start <= window[1] and date.end >= window[0]):
        return None  # e.g. a 2014 photo of an 1880s building filed under "Glasgow in the 1880s"
    return date


def _claims(entity: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    # MediaInfo entities use "statements", Wikidata items use "claims".
    claims = entity.get("statements") or entity.get("claims") or {}
    return claims if isinstance(claims, dict) else {}


def _values(entity: dict[str, Any], prop: str) -> list[Any]:
    out = []
    for st in _claims(entity).get(prop, []):
        snak = st.get("mainsnak", {})
        if st.get("rank") != "deprecated" and snak.get("snaktype") == "value":
            out.append(snak.get("datavalue", {}).get("value"))
    return out


def _coord(value: Any, check_precision: bool) -> tuple[float, float] | None:
    if not isinstance(value, dict) or "latitude" not in value:
        return None
    if value.get("globe", "http://www.wikidata.org/entity/Q2").rsplit("/", 1)[-1] != "Q2":
        return None
    precision = value.get("precision")
    if check_precision and precision is not None and precision > MAX_COORD_PRECISION_DEG:
        return None
    lat, lon = float(value["latitude"]), float(value["longitude"])
    return (lat, lon) if in_area(lat, lon) else None


def mediainfo_location(entity: dict[str, Any]) -> tuple[tuple[float, float], str] | None:
    """P1259 (coordinates of the point of view), else P625, from Commons structured data."""
    for prop in ("P1259", "P625"):
        for value in _values(entity, prop):
            c = _coord(value, check_precision=False)
            if c:
                return c, prop
    return None


def depicted_ids(entity: dict[str, Any]) -> list[str]:
    return [
        v["id"]
        for v in _values(entity, "P180")
        if isinstance(v, dict) and isinstance(v.get("id"), str) and v["id"] not in COARSE_ITEMS
    ]


def item_location(item: dict[str, Any]) -> tuple[float, float] | None:
    """P625 of a depicted Wikidata item, if it is a specific place inside Glasgow."""
    if item.get("id") in COARSE_ITEMS:
        return None
    classes = {v.get("id") for v in _values(item, "P31") if isinstance(v, dict)}
    if classes & COARSE_CLASSES:
        return None
    for value in _values(item, "P625"):
        c = _coord(value, check_precision=True)
        if c:
            return c
    return None


_SUFFIX = (
    r"Street|Road|Lane|Wynd|Vennel|Square|Place|Quay|Bridge|Cross|Row|Terrace|Crescent"
    r"|Brae|Loan|Avenue|Green"
)
_NAMED_STREET = re.compile(rf"\b((?:[A-Z][A-Za-z'’]+ ){{1,3}})({_SUFFIX})\b")
# Historic one-word street names in the old town (no "Street" suffix).
_ONE_WORD = re.compile(
    r"\b(Saltmarket|Gallowgate|Trongate|Candleriggs|Drygate|Broomielaw|Bridgegate|Briggait"
    r"|Rottenrow|Cowcaddens|Stockwell)\b"
)
_LEADING_STOPWORDS = {
    "The", "A", "An", "From", "Off", "In", "Of", "Near", "At", "On", "And", "Looking", "View",
    "Corner", "Junction", "Die", "Der", "Das", "Den", "De", "Het", "Een", "Le", "La", "Ecke",
    "Anfang", "Close", "Closes", "No", "Nr", "Glasgow's", "Slum", "Slop", "Buildings",
    "Houses", "Building", "House",
}  # fmt: skip


# Names shared by several Glasgow districts (Gorbals, Bridgeton, Anderston, ...): a bounded
# geocode would pick one arbitrarily, so these are never used.
AMBIGUOUS_STREETS = {"Main Street", "Church Street", "Water Street", "Back Street"}


def street_names(text: str | None, limit: int = 3) -> list[str]:
    """Glasgow street/place names mentioned in text, in order of appearance."""
    if not text:
        return []
    found: list[tuple[int, str]] = []
    for m in _NAMED_STREET.finditer(text):
        words = m.group(1).split()
        # Keep only what follows the last article/preposition ("Die High Street",
        # "Buildings In High Street"), and drop a leading "Glasgow" unless it is the name
        # itself ("Glasgow Cross", "Glasgow Green").
        stops = [i for i, w in enumerate(words) if w in _LEADING_STOPWORDS]
        if stops:
            words = words[stops[-1] + 1 :]
        if len(words) > 1 and words[0] == "Glasgow":
            words.pop(0)
        name = " ".join([*words, m.group(2)])
        if words and name not in AMBIGUOUS_STREETS:
            found.append((m.start(), name))
    found += [(m.start(), m.group(1)) for m in _ONE_WORD.finditer(text)]
    out: list[str] = []
    for _, name in sorted(found):
        if name not in out:
            out.append(name)
    return out[:limit]


def _norm(name: str) -> str:
    return " ".join(name.lower().replace("’", "'").split())


def pick_nominatim(items: list[dict[str, Any]], street: str) -> tuple[float, float] | None:
    """The first result in Glasgow whose name is exactly `street`, preferring roads.

    Nominatim matches loosely ("Princes Street" -> "West Princes Street", "High Street" ->
    High Street station), so anything that isn't the same name is rejected.
    """
    want = _norm(street)
    matches = []
    for item in items:
        address = item.get("address") or {}
        names = {_norm(str(item.get("name") or "")), _norm(str(address.get("road") or ""))}
        in_glasgow = address.get("city") == "Glasgow" or address.get("county") == "Glasgow City"
        if want in names and in_glasgow:
            lat, lon = float(item["lat"]), float(item["lon"])
            if in_area(lat, lon, GLASGOW_VIEWBOX):
                matches.append((item.get("category") != "highway", lat, lon))
    if not matches:
        return None
    _, lat, lon = min(matches, key=lambda m: m[0])  # stable: highways first, then rank order
    return lat, lon


# ---------------------------------------------------------------------------------------------
# Geocoding (injectable)

Geocoder = Callable[[str], tuple[float, float] | None]


class GeocodeStore(Protocol):
    def get(self, key: str) -> list[dict[str, Any]] | None: ...
    def put(self, key: str, items: list[dict[str, Any]]) -> None: ...


class MemoryGeocodeStore:
    def __init__(self) -> None:
        self.data: dict[str, list[dict[str, Any]]] = {}

    def get(self, key: str) -> list[dict[str, Any]] | None:
        return self.data.get(key)

    def put(self, key: str, items: list[dict[str, Any]]) -> None:
        self.data[key] = items


class DbGeocodeStore:
    """Backed by the `geocode_cache` table shared with /api/geocode (keys are namespaced)."""

    def __init__(self, engine: Engine) -> None:
        self.engine = engine

    def get(self, key: str) -> list[dict[str, Any]] | None:
        from app.models import GeocodeCache

        with Session(self.engine) as session:
            row = session.get(GeocodeCache, key)
            return list(row.result) if row is not None else None

    def put(self, key: str, items: list[dict[str, Any]]) -> None:
        from app.models import GeocodeCache

        with Session(self.engine) as session:
            session.merge(GeocodeCache(query=key, result=items))
            session.commit()


class NominatimGeocoder:
    """Geocode a street name inside Glasgow. At most one request per `min_interval_s`."""

    CACHE_PREFIX = "ingest:glasgow-bounded:"

    def __init__(
        self, client: httpx.Client, store: GeocodeStore, min_interval_s: float = 1.1
    ) -> None:
        self.client = client
        self.store = store
        self.min_interval_s = min_interval_s
        self._last = 0.0
        self.requests = 0

    def __call__(self, street: str) -> tuple[float, float] | None:
        query = f"{street}, Glasgow"
        key = self.CACHE_PREFIX + _norm(query)
        items = self.store.get(key)
        if items is None:
            wait = self.min_interval_s - (time.monotonic() - self._last)
            if wait > 0:
                time.sleep(wait)
            w, s, e, n = GLASGOW_VIEWBOX
            params = {
                "q": query,
                "format": "jsonv2",
                "limit": 5,
                "addressdetails": 1,
                "countrycodes": "gb",
                "viewbox": f"{w},{s},{e},{n}",
                "bounded": 1,
            }
            try:
                resp = get_with_retry(self.client, NOMINATIM_URL, params)
            finally:
                self._last = time.monotonic()
                self.requests += 1
            items = resp.json()
            self.store.put(key, items)
        return pick_nominatim(items, street)


# ---------------------------------------------------------------------------------------------
# Source


@dataclass
class Candidate:
    page: dict[str, Any]
    info: dict[str, Any]
    date: DateRange
    licence: str
    title: str
    description: str | None
    query: str

    @property
    def mid(self) -> str:
        return f"M{self.page['pageid']}"


def page_to_candidate(page: dict[str, Any], query: Query) -> Candidate | None:
    """Licence and date checks for one search result (no location yet)."""
    infos = page.get("imageinfo")
    if not infos:
        return None
    info = infos[0]
    licence = strip_html(meta(info, "LicenseShortName")) or "unknown"
    if not OPEN_LICENCE.match(licence):
        return None
    date = historic_date(meta(info, "DateTimeOriginal"), query.window)
    if date is None:
        return None
    title = page["title"].removeprefix("File:").rsplit(".", 1)[0]
    description = strip_html(meta(info, "ImageDescription"))[:1000] or None
    return Candidate(page, info, date, licence, title, description, query.label)


def to_record(
    c: Candidate, lat: float, lon: float, precision: str, how: str, street: str | None = None
) -> PhotoRecord:
    artist = strip_html(meta(c.info, "Artist")) or "Unknown author"
    pageid = c.page["pageid"]
    return PhotoRecord(
        source=WikimediaCommonsLocated.name,
        source_id=str(pageid),
        title=c.title,
        description=c.description,
        year_start=c.date.start,
        year_end=c.date.end,
        date_precision=c.date.precision,
        lat=lat,
        lon=lon,
        location_precision=precision,
        street=street,
        city="Glasgow",
        image_url=c.info.get("url"),
        thumb_url=c.info.get("thumburl") or c.info.get("url"),
        page_url=c.info.get("descriptionurl") or f"https://commons.wikimedia.org/?curid={pageid}",
        licence=c.licence,
        attribution=f"{artist} / Wikimedia Commons",
        rights="open",
        raw={"title": c.page["title"], "query": c.query, "located_by": how},
    )


def existing_commons_ids(engine: Engine) -> set[str]:
    from app.models import Photo

    with Session(engine) as session:
        rows = session.execute(select(Photo.source_id).where(Photo.source == "wikimedia_commons"))
        return {r[0] for r in rows}


class WikimediaCommonsLocated(Source):
    name = "wikimedia_commons_located"

    def __init__(
        self,
        queries: list[Query] | None = None,
        delay_s: float = 2.0,
        client: httpx.Client | None = None,
        geocoder: Geocoder | None = None,
        existing_ids: set[str] | None = None,
        max_per_query: int = 10_000,
    ) -> None:
        self.queries = queries or default_queries()
        self.delay_s = max(delay_s, 0.0)
        self.client = client or http_client()
        self._geocoder = geocoder
        self._existing = existing_ids
        self.max_per_query = max_per_query
        self._last_request = 0.0
        self._items: dict[str, tuple[float, float] | None] = {}  # Wikidata item -> P625
        self.stats: dict[str, int] = {}
        self._seen: set[str] = set()

    # -- plumbing ---------------------------------------------------------------------------

    def _count(self, key: str, n: int = 1) -> None:
        self.stats[key] = self.stats.get(key, 0) + n

    def _get(self, url: str, params: dict[str, Any]) -> dict[str, Any]:
        """Wikimedia GET with at least `delay_s` between requests."""
        wait = self.delay_s - (time.monotonic() - self._last_request)
        if wait > 0:
            time.sleep(wait)
        try:
            resp = get_with_retry(self.client, url, params)
        finally:
            self._last_request = time.monotonic()
            self._count("requests")
        data: dict[str, Any] = resp.json()
        if "warnings" in data:
            print(f"[{self.name}] API warning: {data['warnings']}", file=sys.stderr)
        return data

    def _entities(self, url: str, ids: list[str]) -> dict[str, dict[str, Any]]:
        out: dict[str, dict[str, Any]] = {}
        for i in range(0, len(ids), BATCH):
            data = self._get(
                url,
                {
                    "action": "wbgetentities",
                    "format": "json",
                    "ids": "|".join(ids[i : i + BATCH]),
                    "props": "claims",
                },
            )
            out.update(data.get("entities", {}))
        return out

    @property
    def geocoder(self) -> Geocoder:
        if self._geocoder is None:
            from app.db import get_engine

            self._geocoder = NominatimGeocoder(http_client(), DbGeocodeStore(get_engine()))
        return self._geocoder

    @property
    def existing(self) -> set[str]:
        if self._existing is None:
            from app.db import get_engine

            self._existing = existing_commons_ids(get_engine())
        return self._existing

    def _params(self, query: Query) -> dict[str, Any]:
        return {
            "action": "query",
            "format": "json",
            "formatversion": 2,
            "generator": "search",
            "gsrnamespace": 6,
            "gsrlimit": BATCH,
            "gsrsearch": f"{query.search} filetype:bitmap",
            "prop": "imageinfo",
            "iiprop": "url|extmetadata",
            "iiurlwidth": 640,
            "iiextmetadatafilter": "DateTimeOriginal|LicenseShortName|Artist|ImageDescription",
        }

    # -- locating ---------------------------------------------------------------------------

    def _locate(self, candidates: list[Candidate]) -> Iterator[PhotoRecord]:
        if not candidates:
            return
        media = self._entities(COMMONS_API, [c.mid for c in candidates])
        wanted = {q for c in candidates for q in depicted_ids(media.get(c.mid, {}))}
        missing = sorted(q for q in wanted if q not in self._items)
        if missing:
            items = self._entities(WIKIDATA_API, missing)
            for qid in missing:
                self._items[qid] = item_location(items.get(qid, {}))
        for c in candidates:
            record = self._locate_one(c, media.get(c.mid, {}))
            if record is None:
                self._count("skipped_unlocatable")
            else:
                self._count(f"located_{record.location_precision}")
                yield record

    def _locate_one(self, c: Candidate, entity: dict[str, Any]) -> PhotoRecord | None:
        found = mediainfo_location(entity)
        if found:
            (lat, lon), prop = found
            return to_record(c, lat, lon, "exact", prop)
        for qid in depicted_ids(entity):
            coords = self._items.get(qid)
            if coords:
                return to_record(c, coords[0], coords[1], "depicted", f"P180:{qid}")
        names = street_names(c.title) or street_names(c.description)
        for name in names:
            try:
                coords = self.geocoder(name)
            except httpx.HTTPError as exc:
                print(f"[{self.name}] geocoding {name!r} failed: {exc}", file=sys.stderr)
                continue
            if coords:
                return to_record(c, coords[0], coords[1], "street", f"nominatim:{name}", name)
        return None

    # -- main loop --------------------------------------------------------------------------

    def _candidates(self, pages: Iterable[dict[str, Any]], query: Query) -> list[Candidate]:
        out = []
        for page in pages:
            pid = str(page.get("pageid"))
            if pid in self._seen:
                continue
            if pid in self.existing:
                self._seen.add(pid)
                self._count("skipped_existing")
                continue
            cand = page_to_candidate(page, query)
            if cand is None:
                # Not marked seen: a later query with a different period may still accept it.
                self._count("skipped_licence_or_date")
                continue
            self._seen.add(pid)
            out.append(cand)
        return out

    def records(self) -> Iterator[PhotoRecord]:
        self._seen = set()
        for query in self.queries:
            params = self._params(query)
            fetched = 0
            while fetched < self.max_per_query:
                data = self._get(COMMONS_API, params)
                pages = data.get("query", {}).get("pages", [])
                fetched += len(pages)
                yield from self._locate(self._candidates(pages, query))
                cont = data.get("continue")
                if not cont:
                    break
                params = {**params, **cont}
            print(
                f"[{self.name}] {query.label}: {fetched} files, stats {self.stats}", file=sys.stderr
            )
