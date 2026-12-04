"""Persistencia dos eventos de acesso do VIVARO."""

from datetime import datetime, timedelta, timezone

from sqlalchemy import case, delete, func, select
from sqlalchemy.orm import Session

from deja_platform_api.fotos.access_monitoring.models import (
    FotosAccessEventModel,
)
from deja_platform_api.tenant_management.models import (
    EnvironmentModel,
    TenantModel,
)
from deja_platform_api.user_management.models import UserModel


class FotosAccessEventRepository:
    """Gerencia o historico de acessos ao VIVARO."""

    RETENTION_DAYS = 30

    def __init__(self, session: Session) -> None:
        self._session = session

    @staticmethod
    def utc_now() -> datetime:
        return datetime.now(timezone.utc).replace(tzinfo=None)

    @classmethod
    def retention_start(cls) -> datetime:
        return cls.utc_now() - timedelta(days=cls.RETENTION_DAYS)

    def add(
        self,
        event: FotosAccessEventModel,
    ) -> FotosAccessEventModel:
        self._session.add(event)

        try:
            self._session.commit()
        except Exception:
            self._session.rollback()
            raise

        return event

    def resolve_environment_scope(
        self,
        environment_id: str,
    ) -> tuple[str, str, str] | None:
        """Resolve a hierarquia institucional real do ambiente."""

        statement = (
            select(
                TenantModel.organization_id,
                TenantModel.id,
                EnvironmentModel.id,
            )
            .select_from(EnvironmentModel)
            .join(
                TenantModel,
                TenantModel.id == EnvironmentModel.tenant_id,
            )
            .where(
                EnvironmentModel.id == environment_id,
            )
        )

        row = self._session.execute(
            statement
        ).one_or_none()

        if row is None:
            return None

        return (
            row[0],
            row[1],
            row[2],
        )


    def _scope_conditions(
        self,
        *,
        organization_id: str,
        tenant_id: str,
        environment_id: str,
        period_start: datetime,
        period_end: datetime,
        user_id: str | None = None,
        event_type: str | None = None,
    ) -> list:
        conditions = [
            FotosAccessEventModel.organization_id == organization_id,
            FotosAccessEventModel.tenant_id == tenant_id,
            FotosAccessEventModel.environment_id == environment_id,
            FotosAccessEventModel.created_at >= max(
                period_start,
                self.retention_start(),
            ),
            FotosAccessEventModel.created_at <= period_end,
        ]

        if user_id is not None:
            conditions.append(
                FotosAccessEventModel.user_id == user_id
            )

        if event_type is not None:
            conditions.append(
                FotosAccessEventModel.event_type == event_type
            )

        return conditions

    def list_events(
        self,
        *,
        organization_id: str,
        tenant_id: str,
        environment_id: str,
        period_start: datetime,
        period_end: datetime,
        user_id: str | None = None,
        event_type: str | None = None,
        page: int = 1,
        page_size: int = 50,
    ) -> tuple[list, int]:
        conditions = self._scope_conditions(
            organization_id=organization_id,
            tenant_id=tenant_id,
            environment_id=environment_id,
            period_start=period_start,
            period_end=period_end,
            user_id=user_id,
            event_type=event_type,
        )

        count_statement = (
            select(func.count(FotosAccessEventModel.id))
            .where(*conditions)
        )

        total = int(
            self._session.scalar(count_statement) or 0
        )

        statement = (
            select(
                FotosAccessEventModel,
                UserModel.name.label("user_name"),
            )
            .join(
                UserModel,
                UserModel.id == FotosAccessEventModel.user_id,
            )
            .where(*conditions)
            .order_by(
                FotosAccessEventModel.created_at.desc(),
                FotosAccessEventModel.id.desc(),
            )
            .offset((page - 1) * page_size)
            .limit(page_size)
        )

        return list(
            self._session.execute(statement).all()
        ), total

    def summarize_users(
        self,
        *,
        organization_id: str,
        tenant_id: str,
        environment_id: str,
        period_start: datetime,
        period_end: datetime,
    ) -> list:
        conditions = self._scope_conditions(
            organization_id=organization_id,
            tenant_id=tenant_id,
            environment_id=environment_id,
            period_start=period_start,
            period_end=period_end,
        )

        statement = (
            select(
                FotosAccessEventModel.user_id,
                UserModel.name.label("user_name"),
                FotosAccessEventModel.event_type,
                func.count(
                    FotosAccessEventModel.id
                ).label("total_events"),
                func.min(
                    FotosAccessEventModel.created_at
                ).label("first_access"),
                func.max(
                    FotosAccessEventModel.created_at
                ).label("last_access"),
            )
            .join(
                UserModel,
                UserModel.id == FotosAccessEventModel.user_id,
            )
            .where(*conditions)
            .group_by(
                FotosAccessEventModel.user_id,
                UserModel.name,
                FotosAccessEventModel.event_type,
            )
        )

        return list(
            self._session.execute(statement).all()
        )

    def summarize_daily(
        self,
        *,
        organization_id: str,
        tenant_id: str,
        environment_id: str,
        period_start: datetime,
        period_end: datetime,
    ) -> list:
        """Consolida atividades por dia no horario de Brasilia."""

        conditions = self._scope_conditions(
            organization_id=organization_id,
            tenant_id=tenant_id,
            environment_id=environment_id,
            period_start=period_start,
            period_end=period_end,
        )

        local_date = func.date(
            func.convert_tz(
                FotosAccessEventModel.created_at,
                "+00:00",
                "-03:00",
            )
        )

        statement = (
            select(
                local_date.label("date"),
                func.count(
                    FotosAccessEventModel.id
                ).label("total_events"),
                func.count(
                    func.distinct(
                        FotosAccessEventModel.user_id
                    )
                ).label("active_users"),
                func.sum(
                    case(
                        (
                            FotosAccessEventModel.event_type == "app_open",
                            1,
                        ),
                        else_=0,
                    )
                ).label("app_opens"),
            )
            .where(*conditions)
            .group_by(local_date)
            .order_by(local_date)
        )

        return list(
            self._session.execute(statement).all()
        )


    def delete_expired_events(self) -> int:
        statement = delete(
            FotosAccessEventModel
        ).where(
            FotosAccessEventModel.created_at
            < self.retention_start()
        )

        try:
            result = self._session.execute(statement)
            deleted = int(result.rowcount or 0)
            self._session.commit()
        except Exception:
            self._session.rollback()
            raise

        return deleted
