"""Photo queries shared by the REST routes and the chat agent."""

from typing import Any

from geoalchemy2 import Geography
from geoalchemy2.functions import ST_X, ST_Y, ST_Intersects, ST_MakeEnvelope
from sqlalchemy import cast, func, or_, select
from sqlalchemy.orm import Session

from app.models import Photo

Row = tuple[Photo, float, float]


def _point(lat: float, lon: float) -> Any:
    return cast(func.ST_SetSRID(func.ST_MakePoint(lon, lat), 4326), Geography)


def _where(
    stmt: Any,
    *,
    bbox: tuple[float, float, float, float] | None,
    near: tuple[float, float, float] | None,
    year_from: int,
    year_to: int,
    text: str | None,
) -> Any:
    if bbox is not None:
        w, s, e, n = bbox
        stmt = stmt.where(ST_Intersects(Photo.geom, ST_MakeEnvelope(w, s, e, n, 4326)))
    if near is not None:
        lat, lon, radius_m = near
        stmt = stmt.where(func.ST_DWithin(cast(Photo.geom, Geography), _point(lat, lon), radius_m))
    stmt = stmt.where(Photo.year_start <= year_to, Photo.year_end >= year_from)
    if text:
        pattern = f"%{text.strip()}%"
        stmt = stmt.where(
            or_(
                Photo.title.ilike(pattern),
                Photo.description.ilike(pattern),
                Photo.street.ilike(pattern),
            )
        )
    return stmt


def find_photos(
    session: Session,
    *,
    bbox: tuple[float, float, float, float] | None = None,
    near: tuple[float, float, float] | None = None,
    year_from: int = 1000,
    year_to: int = 2100,
    text: str | None = None,
    limit: int = 500,
) -> list[Row]:
    """Photos in a bbox and/or within radius_m of (lat, lon), overlapping [year_from, year_to]."""
    stmt = select(Photo, ST_X(Photo.geom), ST_Y(Photo.geom))
    stmt = _where(stmt, bbox=bbox, near=near, year_from=year_from, year_to=year_to, text=text)
    rows = session.execute(stmt.order_by(Photo.year_start, Photo.id).limit(limit)).all()
    return [(p, x, y) for p, x, y in rows]


def count_by_decade(
    session: Session,
    *,
    near: tuple[float, float, float] | None = None,
    year_from: int = 1000,
    year_to: int = 2100,
) -> list[tuple[int, int, int]]:
    """(decade, photos that can be shown, link-only references), ordered by decade."""
    decade = (func.floor(Photo.year_start / 10) * 10).label("decade")
    shown = func.count().filter(Photo.rights == "open")
    linked = func.count().filter(Photo.rights == "link_only")
    stmt = _where(
        select(decade, shown, linked),
        bbox=None,
        near=near,
        year_from=year_from,
        year_to=year_to,
        text=None,
    )
    rows = session.execute(stmt.group_by(decade).order_by(decade)).all()
    return [(int(d), int(o), int(lk)) for d, o, lk in rows]
