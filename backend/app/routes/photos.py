from typing import Annotated, Any

from fastapi import APIRouter, Depends, HTTPException, Query
from geoalchemy2.functions import ST_X, ST_Y
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_session
from app.geo import parse_bbox
from app.models import Photo
from app.queries import find_photos
from app.schemas import PhotoCollection, PhotoFeature, PhotoProps, PointGeometry

router = APIRouter()


def to_feature(photo: Photo, lon: float, lat: float) -> PhotoFeature:
    open_rights = photo.rights == "open"
    props = PhotoProps(
        id=photo.id,
        source=photo.source,
        title=photo.title,
        description=photo.description,
        year_start=photo.year_start,
        year_end=photo.year_end,
        date_precision=photo.date_precision,
        location_precision=photo.location_precision,
        bearing=photo.bearing,
        street=photo.street,
        city=photo.city,
        # link_only records never expose image URLs, even if one slipped into the DB.
        image_url=photo.image_url if open_rights else None,
        thumb_url=photo.thumb_url if open_rights else None,
        page_url=photo.page_url,
        licence=photo.licence,
        attribution=photo.attribution,
        rights=photo.rights,  # type: ignore[arg-type]
    )
    return PhotoFeature(geometry=PointGeometry(coordinates=(lon, lat)), properties=props)


@router.get("/api/photos", response_model=PhotoCollection)
def list_photos(
    session: Annotated[Session, Depends(get_session)],
    bbox: Annotated[str, Query(description="w,s,e,n in WGS84")],
    year_from: Annotated[int, Query(alias="from", ge=1000, le=2100)] = 1800,
    year_to: Annotated[int, Query(alias="to", ge=1000, le=2100)] = 2100,
    limit: Annotated[int, Query(ge=1, le=2000)] = 500,
) -> Any:
    try:
        w, s, e, n = parse_bbox(bbox)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    rows = find_photos(
        session, bbox=(w, s, e, n), year_from=year_from, year_to=year_to, limit=limit
    )
    return PhotoCollection(features=[to_feature(p, x, y) for p, x, y in rows])


@router.get("/api/photos/{photo_id}", response_model=PhotoFeature)
def get_photo(photo_id: int, session: Annotated[Session, Depends(get_session)]) -> Any:
    row = session.execute(
        select(Photo, ST_X(Photo.geom), ST_Y(Photo.geom)).where(Photo.id == photo_id)
    ).first()
    if row is None:
        raise HTTPException(status_code=404, detail="photo not found")
    photo, x, y = row
    return to_feature(photo, x, y)
