"""photos.location_precision: how a photo's point was obtained

Revision ID: 0002
Revises: 0001

'exact' (the file's own coordinates), 'depicted' (coordinates of the depicted place)
or 'street' (geocoded from a street name in the title/description).
"""

import sqlalchemy as sa

from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "photos",
        sa.Column("location_precision", sa.String(16), nullable=False, server_default="exact"),
    )


def downgrade() -> None:
    op.drop_column("photos", "location_precision")
