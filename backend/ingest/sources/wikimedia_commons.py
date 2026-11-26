"""Wikimedia Commons: geotagged files in the "<City> in the <decade>" categories.

We use CirrusSearch with `deepcat:` (category plus subcategories) and `nearcoord:` (geotagged
near the city). The decade category acts as a sanity check on the file's own date: files
dated outside the decade (e.g. a 2024 photo of a memorial filed under the 1960s) are skipped.
Files without a parseable date fall back to the decade range.
"""

import html
import re
import time
from collections.abc import Iterator
from typing import Any

import httpx

from ingest.base import PhotoRecord, Source, get_with_retry, http_client
from ingest.date_parse import DateRange, parse_date

API = "https://commons.wikimedia.org/w/api.php"
CITIES = {"glasgow": {"name": "Glasgow", "lat": 55.8609, "lon": -4.2514, "radius_km": 15}}
DECADES = list(range(1840, 2000, 10))
OPEN_LICENCE = re.compile(r"^(CC0|CC BY|CC-BY|Public domain|PD|No restrictions|Attribution)", re.I)
_TAGS = re.compile(r"<[^>]+>")


def strip_html(value: str | None) -> str:
    return " ".join(html.unescape(_TAGS.sub(" ", value or "")).split())


def meta(info: dict[str, Any], key: str) -> str | None:
    value = info.get("extmetadata", {}).get(key, {}).get("value")
    return str(value) if value is not None else None


def page_to_record(page: dict[str, Any], decade: int, city: str) -> PhotoRecord | None:
    coords = page.get("coordinates")
    infos = page.get("imageinfo")
    if not coords or not infos:
        return None
    info = infos[0]
    licence = strip_html(meta(info, "LicenseShortName")) or "unknown"
    if not OPEN_LICENCE.match(licence):
        return None

    decade_range = DateRange(decade, decade + 9, "decade")
    parsed = parse_date(meta(info, "DateTimeOriginal"))
    if parsed is None:
        date = decade_range
    elif parsed.start <= decade_range.end and parsed.end >= decade_range.start:
        date = parsed
    else:
        return None  # file date contradicts its decade category, likely a modern photo

    title = page["title"].removeprefix("File:").rsplit(".", 1)[0]
    artist = strip_html(meta(info, "Artist")) or "Unknown author"
    description = strip_html(meta(info, "ImageDescription"))[:1000] or None
    return PhotoRecord(
        source="wikimedia_commons",
        source_id=str(page["pageid"]),
        title=title,
        description=description,
        year_start=date.start,
        year_end=date.end,
        date_precision=date.precision,
        lat=coords[0]["lat"],
        lon=coords[0]["lon"],
        city=city,
        image_url=info.get("url"),
        thumb_url=info.get("thumburl") or info.get("url"),
        page_url=info.get("descriptionurl")
        or f"https://commons.wikimedia.org/?curid={page['pageid']}",
        licence=licence,
        attribution=f"{artist} / Wikimedia Commons",
        rights="open",
        raw={"title": page["title"], "decade_category": decade},
    )


class WikimediaCommons(Source):
    name = "wikimedia_commons"

    def __init__(
        self,
        city: str = "glasgow",
        decades: list[int] | None = None,
        max_per_decade: int = 500,
        delay_s: float = 2.0,
        client: httpx.Client | None = None,
    ) -> None:
        self.city = CITIES[city]
        self.decades = decades or DECADES
        self.max_per_decade = max_per_decade
        self.delay_s = delay_s
        self.client = client or http_client()

    def _params(self, decade: int) -> dict[str, str | int]:
        c = self.city
        return {
            "action": "query",
            "format": "json",
            "formatversion": 2,
            "generator": "search",
            "gsrnamespace": 6,
            "gsrlimit": 50,
            "gsrsearch": (
                f'deepcat:"{c["name"]} in the {decade}s" '
                f"nearcoord:{c['radius_km']}km,{c['lat']},{c['lon']}"
            ),
            "prop": "coordinates|imageinfo",
            "colimit": "max",
            "iiprop": "url|extmetadata",
            "iiurlwidth": 640,
            "iiextmetadatafilter": "DateTimeOriginal|LicenseShortName|Artist|ImageDescription",
        }

    def records(self) -> Iterator[PhotoRecord]:
        for decade in self.decades:
            params = self._params(decade)
            seen = 0
            while seen < self.max_per_decade:
                resp = get_with_retry(self.client, API, params)
                data = resp.json()
                for page in data.get("query", {}).get("pages", []):
                    seen += 1
                    record = page_to_record(page, decade, str(self.city["name"]))
                    if record:
                        yield record
                cont = data.get("continue")
                if not cont:
                    break
                params = {**params, **cont}
                time.sleep(self.delay_s)
            time.sleep(self.delay_s)
