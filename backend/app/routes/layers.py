from pathlib import Path
from typing import Any

import yaml
from fastapi import APIRouter

from app.config import DATA_DIR, Settings, get_settings
from app.schemas import Basemap, MapLayer

router = APIRouter()
CONFIG = DATA_DIR / "map_layers.yaml"


def _resolve(entries: list[dict[str, Any]], settings: Settings, field: str) -> list[dict[str, Any]]:
    """Substitute {KEY} placeholders; drop entries whose required key is not configured."""
    secrets = {"MAPTILER_KEY": settings.maptiler_key}
    out = []
    for raw in entries:
        entry = dict(raw)
        key_name = entry.pop("requires_key", None)
        if key_name:
            value = secrets.get(key_name, "")
            if not value:
                continue  # unusable without its key; hide it rather than show broken tiles
            entry[field] = entry[field].replace("{" + key_name + "}", value)
        out.append(entry)
    return out


def load_layers(settings: Settings, path: Path = CONFIG) -> list[MapLayer]:
    raw = yaml.safe_load(path.read_text())["layers"]
    layers = [MapLayer(**e) for e in _resolve(raw, settings, "url")]
    return sorted(layers, key=lambda layer: layer.year_start)


def load_basemaps(settings: Settings, path: Path = CONFIG) -> list[Basemap]:
    raw = yaml.safe_load(path.read_text()).get("basemaps", [])
    return [Basemap(**e) for e in _resolve(raw, settings, "style")]


@router.get("/api/layers", response_model=list[MapLayer])
def list_layers() -> list[MapLayer]:
    return load_layers(get_settings())


@router.get("/api/basemaps", response_model=list[Basemap])
def list_basemaps() -> list[Basemap]:
    return load_basemaps(get_settings())
