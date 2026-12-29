"""Add target SoC to battery override (charge to target)

Revision ID: 0028
Revises: 0027
Create Date: 2026-12-29
"""

from __future__ import annotations

import sqlalchemy as sa
from alembic import op

revision = "0028"
down_revision = "0027"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("battery_override", sa.Column("target_soc", sa.Integer(), nullable=True))


def downgrade() -> None:
    op.drop_column("battery_override", "target_soc")
