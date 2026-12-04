"""add fotos access events

Revision ID: 20261203_0039
Revises: 20261105_0038
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql


revision: str = "20261203_0039"
down_revision: Union[str, None] = "20261105_0038"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "fotos_access_events",
        sa.Column(
            "id",
            sa.String(length=36),
            nullable=False,
        ),
        sa.Column(
            "organization_id",
            sa.String(length=36),
            nullable=False,
        ),
        sa.Column(
            "tenant_id",
            sa.String(length=36),
            nullable=False,
        ),
        sa.Column(
            "environment_id",
            sa.String(length=36),
            nullable=False,
        ),
        sa.Column(
            "user_id",
            sa.String(length=36),
            nullable=False,
        ),
        sa.Column(
            "event_type",
            sa.String(length=32),
            nullable=False,
        ),
        sa.Column(
            "resource_id",
            sa.String(length=36),
            nullable=True,
        ),
        sa.Column(
            "resource_name",
            sa.String(length=255),
            nullable=True,
        ),
        sa.Column(
            "device_type",
            sa.String(length=32),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime().with_variant(mysql.DATETIME(fsp=6), "mysql"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(
            ["organization_id"],
            ["organizations.id"],
            name="fk_fotos_access_events_organization",
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["tenant_id"],
            ["tenants.id"],
            name="fk_fotos_access_events_tenant",
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["environment_id"],
            ["environments.id"],
            name="fk_fotos_access_events_environment",
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name="fk_fotos_access_events_user",
            ondelete="CASCADE",
        ),
    )

    op.create_index(
        "ix_fotos_access_events_scope_date",
        "fotos_access_events",
        [
            "organization_id",
            "tenant_id",
            "environment_id",
            "created_at",
        ],
        unique=False,
    )

    op.create_index(
        "ix_fotos_access_events_user_date",
        "fotos_access_events",
        ["user_id", "created_at"],
        unique=False,
    )

    op.create_index(
        "ix_fotos_access_events_created_at",
        "fotos_access_events",
        ["created_at"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_table("fotos_access_events")
