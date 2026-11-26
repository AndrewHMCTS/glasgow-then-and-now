"""initial schema: photos + geocode_cache

Revision ID: 0001
Revises:
"""

import geoalchemy2
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS postgis")
    op.create_table(
        "photos",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("source", sa.String(64), nullable=False),
        sa.Column("source_id", sa.String(512), nullable=False),
        sa.Column("title", sa.Text, nullable=False),
        sa.Column("description", sa.Text),
        sa.Column("year_start", sa.Integer, nullable=False),
        sa.Column("year_end", sa.Integer, nullable=False),
        sa.Column("date_precision", sa.String(16), nullable=False),
        sa.Column(
            "geom",
            geoalchemy2.Geometry("POINT", srid=4326, spatial_index=False),
            nullable=False,
        ),
        sa.Column("bearing", sa.Float),
        sa.Column("street", sa.String(256)),
        sa.Column("city", sa.String(128), nullable=False),
        sa.Column("image_url", sa.Text),
        sa.Column("thumb_url", sa.Text),
        sa.Column("page_url", sa.Text, nullable=False),
        sa.Column("licence", sa.String(128), nullable=False),
        sa.Column("attribution", sa.Text, nullable=False),
        sa.Column("rights", sa.Enum("open", "link_only", name="rights"), nullable=False),
        sa.Column("raw", postgresql.JSONB),
        sa.Column(
            "ingested_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.UniqueConstraint("source", "source_id", name="uq_photos_source"),
        sa.CheckConstraint("year_start <= year_end", name="ck_photos_years"),
        sa.CheckConstraint(
            "rights = 'open' OR (image_url IS NULL AND thumb_url IS NULL)",
            name="ck_photos_link_only_no_images",
        ),
    )
    op.create_index("ix_photos_geom", "photos", ["geom"], postgresql_using="gist")
    op.create_index("ix_photos_years", "photos", ["year_start", "year_end"])
    op.create_table(
        "geocode_cache",
        sa.Column("query", sa.String(512), primary_key=True),
        sa.Column("result", postgresql.JSONB, nullable=False),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
    )


def downgrade() -> None:
    op.drop_table("geocode_cache")
    op.drop_index("ix_photos_years", table_name="photos")
    op.drop_index("ix_photos_geom", table_name="photos")
    op.drop_table("photos")
    op.execute("DROP TYPE IF EXISTS rights")
