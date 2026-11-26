"""Cached Nominatim lookups, shared by the /api/geocode route and the chat agent."""

import threading
import time
from typing import Any

import httpx
from sqlalchemy.orm import Session

from app.config import get_settings
from app.models import GeocodeCache
from app.schemas import GeocodeResult

NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
_lock = threading.Lock()
_last_call = 0.0


def parse_nominatim(items: list[dict[str, Any]]) -> list[GeocodeResult]:
    results = []
    for item in items:
        bb = item.get("boundingbox")  # [s, n, w, e] as strings
        bbox = (float(bb[2]), float(bb[0]), float(bb[3]), float(bb[1])) if bb else None
        results.append(
            GeocodeResult(
                display_name=item["display_name"],
                lat=float(item["lat"]),
                lon=float(item["lon"]),
                bbox=bbox,
            )
        )
    return results


def _fetch(q: str) -> list[dict[str, Any]]:
    global _last_call
    with _lock:  # Nominatim usage policy: max 1 request/second
        wait = 1.0 - (time.monotonic() - _last_call)
        if wait > 0:
            time.sleep(wait)
        _last_call = time.monotonic()
        resp = httpx.get(
            NOMINATIM_URL,
            params={"q": q, "format": "jsonv2", "limit": 5, "countrycodes": "gb"},
            headers={"User-Agent": get_settings().user_agent},
            timeout=10,
        )
    resp.raise_for_status()
    data: list[dict[str, Any]] = resp.json()
    return data


def geocode(session: Session, q: str) -> list[GeocodeResult]:
    """Look up a place, using the DB cache first. Raises httpx.HTTPError if Nominatim fails."""
    key = " ".join(q.lower().split())
    cached = session.get(GeocodeCache, key)
    if cached is not None:
        return parse_nominatim(cached.result)
    items = _fetch(q)
    session.merge(GeocodeCache(query=key, result=items))
    session.commit()
    return parse_nominatim(items)
