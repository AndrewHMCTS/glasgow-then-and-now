from datetime import datetime
from typing import Any

from geoalchemy2 import Geometry
from sqlalchemy import DateTime, Enum, Float, Index, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


RIGHTS = ("open", "link_only")


class Photo(Base):
    __tablename__ = "photos"
    __table_args__ = (
        UniqueConstraint("source", "source_id", name="uq_photos_source"),
        Index("ix_photos_years", "year_start", "year_end"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    source: Mapped[str] = mapped_column(String(64))
    source_id: Mapped[str] = mapped_column(String(512))
    title: Mapped[str] = mapped_column(Text)
    description: Mapped[str | None] = mapped_column(Text)
    year_start: Mapped[int] = mapped_column(Integer)
    year_end: Mapped[int] = mapped_column(Integer)
    date_precision: Mapped[str] = mapped_column(String(16))
    geom: Mapped[Any] = mapped_column(Geometry("POINT", srid=4326, spatial_index=True))
    # "exact" (file's own coordinates), "depicted" (depicted place) or "street" (geocoded name)
    location_precision: Mapped[str] = mapped_column(String(16), server_default="exact")
    bearing: Mapped[float | None] = mapped_column(Float)
    street: Mapped[str | None] = mapped_column(String(256))
    city: Mapped[str] = mapped_column(String(128))
    image_url: Mapped[str | None] = mapped_column(Text)
    thumb_url: Mapped[str | None] = mapped_column(Text)
    page_url: Mapped[str] = mapped_column(Text)
    licence: Mapped[str] = mapped_column(String(128))
    attribution: Mapped[str] = mapped_column(Text)
    rights: Mapped[str] = mapped_column(Enum(*RIGHTS, name="rights"))
    raw: Mapped[dict[str, Any] | None] = mapped_column(JSONB)
    ingested_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


class GeocodeCache(Base):
    __tablename__ = "geocode_cache"

    query: Mapped[str] = mapped_column(String(512), primary_key=True)
    result: Mapped[Any] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
