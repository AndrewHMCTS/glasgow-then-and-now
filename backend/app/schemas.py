from typing import Literal

from pydantic import BaseModel, Field


class PhotoProps(BaseModel):
    id: int
    source: str
    title: str
    description: str | None
    year_start: int
    year_end: int
    date_precision: str
    location_precision: str
    bearing: float | None
    street: str | None
    city: str
    image_url: str | None
    thumb_url: str | None
    page_url: str
    licence: str
    attribution: str
    rights: Literal["open", "link_only"]


class PointGeometry(BaseModel):
    type: Literal["Point"] = "Point"
    coordinates: tuple[float, float]


class PhotoFeature(BaseModel):
    type: Literal["Feature"] = "Feature"
    geometry: PointGeometry
    properties: PhotoProps


class PhotoCollection(BaseModel):
    type: Literal["FeatureCollection"] = "FeatureCollection"
    features: list[PhotoFeature]


class MapLayer(BaseModel):
    id: str
    name: str
    year_start: int
    year_end: int
    url: str
    attribution: str
    maxzoom: int = 18
    partial: bool = False  # covers only part of the city; drawn over a city-wide base layer


class Basemap(BaseModel):
    id: str
    name: str
    style: str


class GeocodeResult(BaseModel):
    display_name: str
    lat: float
    lon: float
    bbox: tuple[float, float, float, float] | None = None  # w, s, e, n


class NowImage(BaseModel):
    id: str
    thumb_url: str
    captured_at: int | None
    lat: float
    lon: float
    compass_angle: float | None
    is_pano: bool
    distance_m: float
    faces_target: bool
    page_url: str


class NowResponse(BaseModel):
    provider: Literal["mapillary"] = "mapillary"
    configured: bool
    images: list[NowImage]
    attribution: str = "© Mapillary contributors (CC BY-SA 4.0)"


ViewMode = Literal["old", "modern", "compare"]


class SelectedPlace(BaseModel):
    lat: float
    lon: float
    label: str | None = Field(default=None, max_length=200)


class MapState(BaseModel):
    """What the user is looking at, sent with each chat message so Claude has context."""

    year: int = Field(ge=1000, le=2100)
    window: int = Field(ge=0, le=100)
    lat: float = Field(ge=-90, le=90)
    lon: float = Field(ge=-180, le=180)
    zoom: float = Field(ge=0, le=24)
    mode: ViewMode
    historic_layer: str | None = Field(default=None, max_length=200)
    selected: SelectedPlace | None = None


class ChatRequest(BaseModel):
    conversation_id: str | None = Field(default=None, max_length=64)
    message: str = Field(min_length=1, max_length=1000)
    map_state: MapState | None = None


class ChatStatus(BaseModel):
    configured: bool
    model: str | None
