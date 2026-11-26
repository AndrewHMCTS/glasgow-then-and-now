"""Tools the chat agent can call.

Data tools query our own database (and the cached geocoder) and return compact JSON for Claude.
They never include image URLs: photos reach the user only through the existing photo serializer,
which strips link_only images and always carries licence and attribution.

Map tools don't touch the server. They are validated here and passed to the browser as actions.
"""

import json
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, Literal

import httpx
from geoalchemy2.functions import ST_X, ST_Y
from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import get_settings
from app.models import Photo
from app.queries import count_by_decade, find_photos
from app.routes.layers import load_layers
from app.services.geocode import geocode

GLASGOW = (55.8609, -4.2514)
MAX_YEAR = 2100


class _Input(BaseModel):
    model_config = ConfigDict(extra="forbid")


class _Area(_Input):
    place: str | None = Field(
        default=None,
        max_length=200,
        description="A street, building or area, e.g. 'Saltmarket' or 'Glasgow Cross'. "
        "Geocoded within Glasgow. Use this or lat/lon; omit both to cover the whole city.",
    )
    lat: float | None = Field(default=None, ge=-90, le=90)
    lon: float | None = Field(default=None, ge=-180, le=180)
    radius_m: int = Field(default=300, ge=25, le=5000, description="Search radius in metres.")

    @model_validator(mode="after")
    def _both_or_neither(self) -> "_Area":
        if (self.lat is None) != (self.lon is None):
            raise ValueError("give both lat and lon, or neither")
        return self


class SearchPhotos(_Area):
    year_from: int = Field(default=1840, ge=1000, le=MAX_YEAR)
    year_to: int = Field(default=MAX_YEAR, ge=1000, le=MAX_YEAR)
    text: str | None = Field(
        default=None, max_length=100, description="Words to match in titles or descriptions."
    )
    limit: int = Field(default=15, ge=1, le=25)


class PhotoDetails(_Input):
    id: int = Field(description="Photo id from a search result.")


class CoverageByDecade(_Area):
    pass


class Geocode(_Input):
    place: str = Field(min_length=2, max_length=200)


class LayersForYear(_Input):
    year: int = Field(ge=1000, le=MAX_YEAR)


class SetTime(_Input):
    year: int = Field(ge=1840, le=MAX_YEAR, description="Year to move the timeline to.")
    window: Literal[2, 5, 10, 25] = Field(
        default=10, description="Show photos within this many years either side."
    )


class FlyTo(_Input):
    lat: float = Field(ge=-90, le=90)
    lon: float = Field(ge=-180, le=180)
    zoom: float = Field(default=16, ge=10, le=19)
    label: str | None = Field(
        default=None, max_length=100, description="Short name shown to the user."
    )


class SetView(_Input):
    mode: Literal["old", "modern", "compare"] = Field(
        description="old = historic OS map, modern = today's map, compare = side-by-side swipe."
    )
    layer_id: str | None = Field(
        default=None,
        max_length=100,
        description="A specific historic map id from map_layers_for_year; omit to match the "
        "timeline.",
    )


class OpenPhoto(_Input):
    id: int


@dataclass
class ToolOutcome:
    content: str
    is_error: bool = False
    action: dict[str, Any] | None = None  # map action for the browser


@dataclass
class ToolContext:
    """Everything a tool needs. Tests swap in fakes."""

    session_factory: Callable[[], Session]
    geocoder: Callable[[Session, str], list[Any]] = geocode
    layers: Callable[[], list[Any]] = field(default=lambda: load_layers(get_settings()))


def _years(p: Photo) -> str:
    return str(p.year_start) if p.year_start == p.year_end else f"{p.year_start}-{p.year_end}"


def _summary(p: Photo) -> dict[str, Any]:
    return {
        "id": p.id,
        "title": p.title,
        "years": _years(p),
        "date_precision": p.date_precision,
        "location_precision": p.location_precision,
        "street": p.street,
        "source": p.source,
        "rights": p.rights,
    }


def _centre(ctx: ToolContext, s: Session, args: _Area) -> tuple[float, float, str] | None | str:
    """Resolve the search centre. Returns None for city-wide, or an error string."""
    if args.lat is not None and args.lon is not None:
        return args.lat, args.lon, f"{args.lat:.5f},{args.lon:.5f}"
    if not args.place:
        return None
    query = args.place if "," in args.place else f"{args.place}, Glasgow"
    try:
        hits = ctx.geocoder(s, query)
    except httpx.HTTPError:
        return "The geocoder is unavailable right now; try again or give coordinates."
    if not hits:
        return f"Couldn't find '{args.place}' in Glasgow."
    top = hits[0]
    return top.lat, top.lon, top.display_name.split(",")[0]


def search_photos(ctx: ToolContext, args: SearchPhotos) -> ToolOutcome:
    with ctx.session_factory() as s:
        centre = _centre(ctx, s, args)
        if isinstance(centre, str):
            return ToolOutcome(centre, is_error=True)
        near = (centre[0], centre[1], float(args.radius_m)) if centre else None
        rows = find_photos(
            s,
            near=near,
            year_from=args.year_from,
            year_to=args.year_to,
            text=args.text,
            limit=args.limit + 1,
        )
        more = len(rows) > args.limit
        result: dict[str, Any] = {
            "centre": (
                {"lat": centre[0], "lon": centre[1], "name": centre[2], "radius_m": args.radius_m}
                if centre
                else "whole city"
            ),
            "years": f"{args.year_from}-{args.year_to}",
            "photos": [_summary(p) for p, _x, _y in rows[: args.limit]],
            "more_available": more,
        }
    return ToolOutcome(json.dumps(result))


def _load(s: Session, photo_id: int) -> tuple[Photo, float, float] | None:
    row = s.execute(
        select(Photo, ST_X(Photo.geom), ST_Y(Photo.geom)).where(Photo.id == photo_id)
    ).first()
    return None if row is None else (row[0], row[1], row[2])


def photo_details(ctx: ToolContext, args: PhotoDetails) -> ToolOutcome:
    with ctx.session_factory() as s:
        row = _load(s, args.id)
        if row is None:
            return ToolOutcome(f"No photo with id {args.id}.", is_error=True)
        p, lon, lat = row
        detail = _summary(p) | {
            "description": (p.description or "")[:800] or None,
            "lat": lat,
            "lon": lon,
            "bearing": p.bearing,
            "city": p.city,
            "licence": p.licence,
            "attribution": p.attribution,
        }
    return ToolOutcome(json.dumps(detail))


def coverage_by_decade(ctx: ToolContext, args: CoverageByDecade) -> ToolOutcome:
    with ctx.session_factory() as s:
        centre = _centre(ctx, s, args)
        if isinstance(centre, str):
            return ToolOutcome(centre, is_error=True)
        near = (centre[0], centre[1], float(args.radius_m)) if centre else None
        rows = count_by_decade(s, near=near)
    result = {
        "centre": centre[2] if centre else "whole city",
        "radius_m": args.radius_m if centre else None,
        "decades": [{"decade": d, "photos": o, "link_only": lk} for d, o, lk in rows],
    }
    return ToolOutcome(json.dumps(result))


def geocode_place(ctx: ToolContext, args: Geocode) -> ToolOutcome:
    query = args.place if "," in args.place else f"{args.place}, Glasgow"
    with ctx.session_factory() as s:
        try:
            hits = ctx.geocoder(s, query)
        except httpx.HTTPError:
            return ToolOutcome("The geocoder is unavailable right now.", is_error=True)
    if not hits:
        return ToolOutcome(f"Couldn't find '{args.place}'.", is_error=True)
    return ToolOutcome(
        json.dumps([{"name": h.display_name, "lat": h.lat, "lon": h.lon} for h in hits[:3]])
    )


def layers_for_year(ctx: ToolContext, args: LayersForYear) -> ToolOutcome:
    layers = ctx.layers()
    covering = [
        {"id": m.id, "name": m.name, "years": f"{m.year_start}-{m.year_end}", "partial": m.partial}
        for m in layers
        if m.year_start <= args.year <= m.year_end
    ]
    others = [f"{m.id} ({m.year_start}-{m.year_end})" for m in layers]
    return ToolOutcome(json.dumps({"covering": covering, "all_layers": others}))


def set_time(_ctx: ToolContext, args: SetTime) -> ToolOutcome:
    return ToolOutcome(
        f"Timeline moved to {args.year} ±{args.window}.",
        action={"name": "set_time", "args": args.model_dump()},
    )


def fly_to(_ctx: ToolContext, args: FlyTo) -> ToolOutcome:
    return ToolOutcome(
        "Map moved.",
        action={"name": "fly_to", "args": args.model_dump()},
    )


def set_view(ctx: ToolContext, args: SetView) -> ToolOutcome:
    if args.layer_id is not None and args.layer_id not in {m.id for m in ctx.layers()}:
        return ToolOutcome(
            f"Unknown layer '{args.layer_id}'. Use an id from map_layers_for_year.",
            is_error=True,
        )
    return ToolOutcome(
        f"View set to {args.mode}.", action={"name": "set_view", "args": args.model_dump()}
    )


def open_photo(ctx: ToolContext, args: OpenPhoto) -> ToolOutcome:
    with ctx.session_factory() as s:
        row = _load(s, args.id)
    if row is None:
        return ToolOutcome(f"No photo with id {args.id}.", is_error=True)
    return ToolOutcome(
        "Photo opened in the side panel.", action={"name": "open_photo", "args": {"id": args.id}}
    )


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    model: type[_Input]
    run: Callable[[ToolContext, Any], ToolOutcome]


TOOLS: list[Tool] = [
    Tool(
        "search_photos",
        "Find historic photos in the archive near a place or point, within a year range. "
        "Returns ids, titles, years and how precise the date and location are.",
        SearchPhotos,
        search_photos,
    ),
    Tool(
        "photo_details",
        "Full details of one photo: description, coordinates, camera bearing, licence, "
        "attribution.",
        PhotoDetails,
        photo_details,
    ),
    Tool(
        "coverage_by_decade",
        "Count photos per decade near a place (or city-wide), to see which periods are well "
        "covered.",
        CoverageByDecade,
        coverage_by_decade,
    ),
    Tool("geocode", "Find coordinates for a Glasgow street or place.", Geocode, geocode_place),
    Tool(
        "map_layers_for_year",
        "Which historic OS maps cover a year, plus the ids of all available maps.",
        LayersForYear,
        layers_for_year,
    ),
    Tool("set_time", "Move the user's timeline to a year and photo window.", SetTime, set_time),
    Tool("fly_to", "Move the user's map to a point.", FlyTo, fly_to),
    Tool(
        "set_view",
        "Switch the user's map between the historic map, today's map and the compare swipe.",
        SetView,
        set_view,
    ),
    Tool("open_photo", "Open one photo in the user's side panel.", OpenPhoto, open_photo),
]
BY_NAME = {t.name: t for t in TOOLS}


def _schema(model: type[_Input]) -> dict[str, Any]:
    schema = model.model_json_schema()
    schema.pop("title", None)
    for prop in schema.get("properties", {}).values():
        prop.pop("title", None)
    return schema


def tool_params() -> list[dict[str, Any]]:
    """Tool definitions for the Messages API. Inputs are validated by run_tool before use."""
    return [
        {
            "name": t.name,
            "description": t.description,
            "input_schema": _schema(t.model),
            "eager_input_streaming": True,
        }
        for t in TOOLS
    ]


def run_tool(ctx: ToolContext, name: str, raw: Any) -> ToolOutcome:
    tool = BY_NAME.get(name)
    if tool is None:
        return ToolOutcome(f"Unknown tool '{name}'.", is_error=True)
    try:
        args = tool.model.model_validate(raw)
    except ValidationError as exc:
        return ToolOutcome(f"Invalid input: {exc.errors(include_url=False)}", is_error=True)
    return tool.run(ctx, args)
