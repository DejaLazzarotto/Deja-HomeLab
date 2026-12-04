"""Modelo de eventos de acesso e navegacao do VIVARO."""

from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, Index, String
from sqlalchemy.dialects.mysql import DATETIME
from sqlalchemy.orm import Mapped, mapped_column

from deja_platform_api.core.database import Base


class FotosAccessEventModel(Base):
    """Evento de atividade de um usuario autenticado no VIVARO."""

    __tablename__ = "fotos_access_events"

    __table_args__ = (
        Index(
            "ix_fotos_access_events_scope_date",
            "organization_id",
            "tenant_id",
            "environment_id",
            "created_at",
        ),
        Index(
            "ix_fotos_access_events_user_date",
            "user_id",
            "created_at",
        ),
        Index(
            "ix_fotos_access_events_created_at",
            "created_at",
        ),
    )

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    organization_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey(
            "organizations.id",
            name="fk_fotos_access_events_organization",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    tenant_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey(
            "tenants.id",
            name="fk_fotos_access_events_tenant",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    environment_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey(
            "environments.id",
            name="fk_fotos_access_events_environment",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    user_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey(
            "users.id",
            name="fk_fotos_access_events_user",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    event_type: Mapped[str] = mapped_column(
        String(32),
        nullable=False,
    )

    resource_id: Mapped[str | None] = mapped_column(
        String(36),
        nullable=True,
    )

    resource_name: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    device_type: Mapped[str | None] = mapped_column(
        String(32),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime().with_variant(DATETIME(fsp=6), "mysql"),
        nullable=False,
        default=lambda: datetime.now(timezone.utc).replace(
            tzinfo=None,
        ),
    )
