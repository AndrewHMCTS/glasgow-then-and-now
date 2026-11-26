from typing import Annotated, Any

import httpx
from fastapi import APIRouter, HTTPException, Query

from app.config import get_settings
from app.geo import angle_diff, bearing_deg, haversine_m
from app.schemas import NowImage, NowResponse

router = APIRouter()

GRAPH_URL = "https://graph.mapillary.com/images"
FIELDS = "id,thumb_1024_url,captured_at,geometry,compass_angle,is_pano"
FACING_TOLERANCE = 45.0  # degrees either side of "looking straight at the spot"
NEAR_M = 15.0  # closer than this, the camera is effectively at the spot and direction matters less


def _score(distance_m: float, view_diff: float, bearing_diff: float | None) -> float:
    """Lower is better. Metres plus a penalty for looking away from the spot (and, when the
    historic photo's own bearing is known, for facing a different way from it)."""
    weight = min(1.0, distance_m / NEAR_M)
    score = distance_m + 0.6 * view_diff * weight
    if bearing_diff is not None:
        score += 0.4 * bearing_diff
    return score


def parse_mapillary(
    data: dict[str, Any], lat: float, lon: float, limit: int, bearing: float | None = None
) -> list[NowImage]:
    scored: list[tuple[float, NowImage]] = []
    for item in data.get("data", []):
        if not item.get("thumb_1024_url"):
            continue
        ilon, ilat = item["geometry"]["coordinates"]
        distance = haversine_m(lat, lon, ilat, ilon)
        compass = item.get("compass_angle")
        is_pano = bool(item.get("is_pano"))
        if is_pano:
            view_diff, bearing_diff = 0.0, (0.0 if bearing is not None else None)
        elif compass is None:
            view_diff, bearing_diff = 90.0, (90.0 if bearing is not None else None)
        else:
            to_target = bearing_deg(ilat, ilon, lat, lon)
            view_diff = angle_diff(compass, to_target) if distance >= 3 else 0.0
            bearing_diff = angle_diff(compass, bearing) if bearing is not None else None
        image = NowImage(
            id=str(item["id"]),
            thumb_url=item["thumb_1024_url"],
            captured_at=item.get("captured_at"),
            lat=ilat,
            lon=ilon,
            compass_angle=compass,
            is_pano=is_pano,
            distance_m=round(distance, 1),
            faces_target=view_diff <= FACING_TOLERANCE,
            page_url=f"https://www.mapillary.com/app/?pKey={item['id']}&focus=photo",
        )
        scored.append((_score(distance, view_diff, bearing_diff), image))
    scored.sort(key=lambda pair: pair[0])
    return [image for _, image in scored[:limit]]


@router.get("/api/now", response_model=NowResponse)
def now_imagery(
    lat: Annotated[float, Query(ge=-90, le=90)],
    lon: Annotated[float, Query(ge=-180, le=180)],
    bearing: Annotated[float | None, Query(ge=0, lt=360)] = None,
    limit: Annotated[int, Query(ge=1, le=20)] = 6,
) -> NowResponse:
    token = get_settings().mapillary_token
    if not token:
        return NowResponse(configured=False, images=[])
    d = 0.0012  # ~130 m box; keeps Mapillary queries small and fast
    params: dict[str, str | int] = {
        "access_token": token,
        "fields": FIELDS,
        "bbox": f"{lon - d},{lat - d},{lon + d},{lat + d}",
        "limit": 100,
    }
    try:
        resp = httpx.get(GRAPH_URL, params=params, timeout=15)
        resp.raise_for_status()
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail="Mapillary unavailable") from exc
    return NowResponse(
        configured=True, images=parse_mapillary(resp.json(), lat, lon, limit, bearing)
    )
