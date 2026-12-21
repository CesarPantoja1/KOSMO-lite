"""widen traceability_edges.target_id to 512 chars

Revision ID: 0025_widen_traceability_target
Revises: 0024_ai_catalog_models
Create Date: 2026-12-20
"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

revision: str = "0025_widen_traceability_target"
down_revision: str | Sequence[str] | None = "0024_ai_catalog_models"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.alter_column(
        "traceability_edges",
        "target_id",
        existing_type=sa.String(length=64),
        type_=sa.String(length=512),
        existing_nullable=False,
    )


def downgrade() -> None:
    op.alter_column(
        "traceability_edges",
        "target_id",
        existing_type=sa.String(length=512),
        type_=sa.String(length=64),
        existing_nullable=False,
    )
