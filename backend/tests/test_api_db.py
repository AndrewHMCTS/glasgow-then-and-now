"""DB-backed API tests. Run inside docker compose (needs PostGIS with migrations applied)."""

import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.db import get_engine
from app.main import app
from app.models import Photo
from ingest.base import PhotoRecord, upsert

pytestmark = pytest.mark.db

if not os.environ.get("DATABASE_URL"):
    pytest.skip("DATABASE_URL not set", allow_module_level=True)

SRC = "pytest_fixture"


@pytest.fixture
def seeded() -> object:
    records = [
        PhotoRecord(
            source=SRC,
            source_id="a",
            title="Old tram",
            year_start=1955,
            year_end=1955,
            date_precision="year",
            lat=55.8610,
            lon=-4.2510,
            page_url="https://e/a",
            licence="CC BY 2.0",
            attribution="A",
            rights="open",
            image_url="https://e/a.jpg",
            thumb_url="https://e/a_t.jpg",
        ),
        PhotoRecord(
            source=SRC,
            source_id="b",
            title="Archive print",
            year_start=1900,
            year_end=1910,
            date_precision="range",
            lat=55.8615,
            lon=-4.2520,
            page_url="https://e/b",
            licence="All rights reserved",
            attribution="B",
            rights="link_only",
            location_precision="street",
        ),
    ]
    with Session(get_engine()) as s:
        upsert(s, records)
        upsert(s, records)  # idempotent
    yield
    with Session(get_engine()) as s:
        s.execute(delete(Photo).where(Photo.source == SRC))
        s.commit()


def test_photos_bbox_and_time_filter(seeded: object) -> None:
    client = TestClient(app)
    bbox = "-4.26,55.855,-4.24,55.865"
    all_ = client.get("/api/photos", params={"bbox": bbox, "from": 1800, "to": 2000}).json()
    mine = [f for f in all_["features"] if f["properties"]["source"] == SRC]
    assert len(mine) == 2
    sixties = client.get("/api/photos", params={"bbox": bbox, "from": 1950, "to": 1960}).json()
    ids = {
        f["properties"]["title"] for f in sixties["features"] if f["properties"]["source"] == SRC
    }
    assert ids == {"Old tram"}
    link_only = next(f for f in mine if f["properties"]["rights"] == "link_only")
    assert link_only["properties"]["image_url"] is None
    assert link_only["properties"]["location_precision"] == "street"
    tram = next(f for f in mine if f["properties"]["title"] == "Old tram")
    assert tram["properties"]["location_precision"] == "exact"  # PhotoRecord default


def test_photo_detail_and_404(seeded: object) -> None:
    client = TestClient(app)
    bbox = "-4.26,55.855,-4.24,55.865"
    feats = client.get("/api/photos", params={"bbox": bbox}).json()["features"]
    pid = next(f["properties"]["id"] for f in feats if f["properties"]["source"] == SRC)
    assert client.get(f"/api/photos/{pid}").status_code == 200
    assert client.get("/api/photos/999999999").status_code == 404


def test_bad_bbox_is_422() -> None:
    assert TestClient(app).get("/api/photos", params={"bbox": "nope"}).status_code == 422


def test_agent_search_and_coverage(seeded: object) -> None:
    import json

    from sqlalchemy.orm import sessionmaker

    from app.agent.tools import ToolContext, run_tool

    ctx = ToolContext(session_factory=sessionmaker(bind=get_engine()))
    near = {"lat": 55.8612, "lon": -4.2515, "radius_m": 150}
    out = run_tool(ctx, "search_photos", near | {"year_from": 1890, "year_to": 1960})
    photos = [p for p in json.loads(out.content)["photos"] if p["source"] == SRC]
    assert {p["title"] for p in photos} == {"Old tram", "Archive print"}
    assert "url" not in out.content.lower()  # never hands image or page URLs to Claude

    text = run_tool(ctx, "search_photos", near | {"text": "tram"})
    assert [p["title"] for p in json.loads(text.content)["photos"]] == ["Old tram"]

    far = run_tool(ctx, "search_photos", {"lat": 55.90, "lon": -4.40, "radius_m": 100})
    assert not [p for p in json.loads(far.content)["photos"] if p["source"] == SRC]

    cov = json.loads(run_tool(ctx, "coverage_by_decade", near).content)["decades"]
    by_decade = {d["decade"]: d for d in cov}
    assert by_decade[1950]["photos"] >= 1
    assert by_decade[1900]["link_only"] >= 1

    pid = photos[0]["id"]
    detail = json.loads(run_tool(ctx, "photo_details", {"id": pid}).content)
    assert detail["id"] == pid and "image_url" not in detail
    assert run_tool(ctx, "open_photo", {"id": pid}).action == {
        "name": "open_photo",
        "args": {"id": pid},
    }
    assert run_tool(ctx, "open_photo", {"id": -1}).is_error
