"""Add optional model restrictions to subscription accounts."""

import sqlalchemy as sa
from alembic import op

revision = "20261128_000000_add_account_allowed_models"
down_revision = "20260918_000000_merge_scim_and_overflow_heads"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("accounts", sa.Column("allowed_models", sa.JSON(none_as_null=True), nullable=True))


def downgrade() -> None:
    op.drop_column("accounts", "allowed_models")
