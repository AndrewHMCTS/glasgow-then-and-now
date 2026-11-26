import time
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from typing import Any, Literal

import httpx
from sqlalchemy import func
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.config import get_settings
from app.models import Photo


@dataclass
class PhotoRecord:
    source: str
    source_id: str
    title: str
    year_start: int
    year_end: int
    date_precision: str
    lat: float
    lon: float
    page_url: str
    licence: str
    attribution: str
    rights: Literal["open", "link_only"]
    city: str = "Glasgow"
    location_precision: str = "exact"  # "exact" | "depicted" | "street"
    description: str | None = None
    street: str | None = None
    bearing: float | None = None
    image_url: str | None = None
    thumb_url: str | None = None
    raw: dict[str, Any] | None = field(default=None, repr=False)

    def __post_init__(self) -> None:
        if self.rights == "link_only":
            # Enforced here as well as in the API: never keep image URLs for link-only sources.
            self.image_url = None
            self.thumb_url = None


class Source:
    name: str = "base"

    def records(self) -> Iterator[PhotoRecord]:
        raise NotImplementedError


def http_client(transport: httpx.BaseTransport | None = None) -> httpx.Client:
    return httpx.Client(
        headers={"User-Agent": get_settings().user_agent},
        timeout=30,
        transport=transport,
    )


def get_with_retry(
    client: httpx.Client, url: str, params: dict[str, Any], retries: int = 5
) -> httpx.Response:
    """GET that backs off on 429/5xx (honouring Retry-After) and on timeouts/connection errors."""
    for attempt in range(retries + 1):
        try:
            resp = client.get(url, params=params)
        except httpx.TransportError:
            if attempt == retries:
                raise
            time.sleep(min(5.0 * 2**attempt, 120))
            continue
        if resp.status_code != 429 and resp.status_code < 500:
            resp.raise_for_status()
            return resp
        if attempt == retries:
            resp.raise_for_status()
        retry_after = resp.headers.get("Retry-After", "")
        wait = float(retry_after) if retry_after.isdigit() else 2.0 * 2**attempt
        time.sleep(min(wait, 120))
    raise AssertionError("unreachable")


def upsert(session: Session, records: Iterable[PhotoRecord]) -> int:
    count = 0
    try:
        for r in records:
            values = {k: v for k, v in r.__dict__.items() if k not in ("lat", "lon")} | {
                "geom": func.ST_SetSRID(func.ST_MakePoint(r.lon, r.lat), 4326)
            }
            stmt = insert(Photo).values(**values)
            update: dict[str, Any] = {
                k: stmt.excluded[k] for k in values if k not in ("source", "source_id")
            }
            update["ingested_at"] = func.now()
            session.execute(stmt.on_conflict_do_update(constraint="uq_photos_source", set_=update))
            count += 1
            if count % 50 == 0:
                session.commit()
    finally:
        session.commit()  # keep partial progress if the source fails mid-run
    return count
