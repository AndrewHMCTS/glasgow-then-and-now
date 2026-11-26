from pathlib import Path

import pytest

from app.config import Settings
from app.geo import angle_diff, bearing_deg, haversine_m, parse_bbox
from app.routes.geocode import parse_nominatim
from app.routes.layers import load_basemaps, load_layers
from app.routes.now import parse_mapillary

LAYERS = Path(__file__).resolve().parent.parent / "data" / "map_layers.yaml"


def test_keyed_layers_hidden_without_key() -> None:
    layers = load_layers(Settings(maptiler_key=""), LAYERS)
    assert layers, "keyless NLS layers should still be served"
    assert not any("maptiler.com" in layer.url for layer in layers)


def test_layers_substitute_key_and_sort() -> None:
    layers = load_layers(Settings(maptiler_key="abc123"), LAYERS)
    keyed = [layer for layer in layers if "maptiler.com" in layer.url]
    assert keyed and all("key=abc123" in layer.url for layer in keyed)
    assert not any("{MAPTILER_KEY}" in layer.url for layer in layers)
    assert [layer.year_start for layer in layers] == sorted(layer.year_start for layer in layers)
    assert all("National Library of Scotland" in layer.attribution for layer in layers)


def test_partial_layers_have_citywide_cover() -> None:
    # With MAPTILER_KEY set (the normal setup). Without it, 1944-48 has no city-wide base layer.
    layers = load_layers(Settings(maptiler_key="k"), LAYERS)
    for part in (layer for layer in layers if layer.partial):
        assert any(
            not other.partial and other.year_start <= part.year_start <= other.year_end
            for other in layers
        ), f"{part.id} has no city-wide layer underneath it"


def test_parse_bbox() -> None:
    assert parse_bbox("-4.3,55.85,-4.2,55.87") == (-4.3, 55.85, -4.2, 55.87)
    with pytest.raises(ValueError):
        parse_bbox("-4.2,55.85,-4.3,55.87")
    with pytest.raises(ValueError):
        parse_bbox("1,2,3")


def test_haversine() -> None:
    # Glasgow Central -> Queen Street station is roughly 650 m.
    d = haversine_m(55.8597, -4.2577, 55.8621, -4.2510)
    assert 400 < d < 700


def test_parse_nominatim() -> None:
    items = [
        {
            "display_name": "Buchanan Street, Glasgow",
            "lat": "55.8617",
            "lon": "-4.2537",
            "boundingbox": ["55.858", "55.865", "-4.255", "-4.252"],
        }
    ]
    (r,) = parse_nominatim(items)
    assert r.lat == pytest.approx(55.8617)
    assert r.bbox == (-4.255, 55.858, -4.252, 55.865)


def _img(i: int, lon: float, lat: float, compass: float | None = None, pano: bool = False):  # type: ignore[no-untyped-def]
    return {
        "id": i,
        "thumb_1024_url": f"https://x/{i}",
        "geometry": {"coordinates": [lon, lat]},
        "compass_angle": compass,
        "is_pano": pano,
    }


SPOT = (55.8609, -4.2514)


def test_parse_mapillary_skips_images_without_thumbnails() -> None:
    data = {"data": [_img(1, -4.2514, 55.8609), {"id": 2, "geometry": {"coordinates": [0, 0]}}]}
    images = parse_mapillary(data, *SPOT, limit=5)
    assert [i.id for i in images] == ["1"]
    assert images[0].page_url.endswith("pKey=1&focus=photo")


def test_parse_mapillary_prefers_camera_facing_the_spot() -> None:
    # Both ~40 m south of the spot. One looks north (at it), the other looks south (away).
    south = 55.8609 - 0.00036
    data = {"data": [_img(1, -4.2514, south, compass=180), _img(2, -4.2514, south, compass=0)]}
    images = parse_mapillary(data, *SPOT, limit=5)
    assert [i.id for i in images] == ["2", "1"]
    assert images[0].faces_target and not images[1].faces_target


def test_parse_mapillary_facing_beats_slightly_closer_looking_away() -> None:
    away = _img(1, -4.2514, 55.8609 - 0.00027, compass=180)  # ~30 m, looking away
    facing = _img(2, -4.2514, 55.8609 - 0.00045, compass=0)  # ~50 m, looking at the spot
    images = parse_mapillary({"data": [away, facing]}, *SPOT, limit=5)
    assert images[0].id == "2"


def test_parse_mapillary_uses_historic_bearing_and_panoramas() -> None:
    # At the spot itself, the historic photo's bearing (east, 90) decides.
    data = {
        "data": [
            _img(1, -4.2514, 55.8609, compass=270),
            _img(2, -4.2514, 55.8609, compass=95),
            _img(3, -4.2514, 55.86092, pano=True),
        ]
    }
    images = parse_mapillary(data, *SPOT, limit=5, bearing=90)
    assert images[0].id in {"2", "3"}
    assert images[-1].id == "1"


def test_bearing_helpers() -> None:
    assert bearing_deg(55.0, -4.0, 56.0, -4.0) == pytest.approx(0, abs=0.01)
    assert bearing_deg(55.0, -4.0, 55.0, -3.9) == pytest.approx(90, abs=0.1)
    assert angle_diff(350, 10) == pytest.approx(20)
    assert angle_diff(90, 270) == pytest.approx(180)


def test_basemaps_hide_keyed_styles_without_key() -> None:
    assert [b.id for b in load_basemaps(Settings(maptiler_key=""), LAYERS)] == ["light", "streets"]
    keyed = load_basemaps(Settings(maptiler_key="k1"), LAYERS)
    assert [b.id for b in keyed] == ["light", "streets", "satellite"]
    assert keyed[2].style.endswith("key=k1")
