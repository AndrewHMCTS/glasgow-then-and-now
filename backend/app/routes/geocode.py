from typing import Annotated

import httpx
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db import get_session
from app.schemas import GeocodeResult
from app.services.geocode import geocode as lookup
from app.services.geocode import parse_nominatim

__all__ = ["router", "parse_nominatim"]

router = APIRouter()


@router.get("/api/geocode", response_model=list[GeocodeResult])
def geocode(
    q: Annotated[str, Query(min_length=2, max_length=200)],
    session: Annotated[Session, Depends(get_session)],
) -> list[GeocodeResult]:
    try:
        return lookup(session, q)
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail="geocoder unavailable") from exc
