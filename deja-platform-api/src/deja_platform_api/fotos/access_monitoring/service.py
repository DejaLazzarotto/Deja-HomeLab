"""Regras de monitoramento de acessos do VIVARO."""

from datetime import datetime, timedelta, timezone

from fastapi import HTTPException

from deja_platform_api.authentication.authorization import (
    AuthorizationService,
)
from deja_platform_api.authentication.schemas import AuthenticatedUser
from deja_platform_api.fotos.access_monitoring.models import (
    FotosAccessEventModel,
)
from deja_platform_api.fotos.access_monitoring.repository import (
    FotosAccessEventRepository,
)
from deja_platform_api.fotos.access_monitoring.schemas import (
    AccessDailySummary,
    AccessEventCreate,
    AccessEventPage,
    AccessEventResponse,
    AccessEventType,
    AccessMonitoringSummary,
    AccessUserSummary,
)
from deja_platform_api.fotos.albums.service import FotosAlbumService
from deja_platform_api.fotos.media.service import FotosMediaService
from deja_platform_api.fotos.people.service import FotosPersonService
from deja_platform_api.user_management.models import UserModuleRole


class FotosAccessMonitoringService:
    """Registra e consulta atividades autenticadas do VIVARO."""

    COUNTER_FIELDS = {
        AccessEventType.APP_OPEN: "app_opens",
        AccessEventType.LOGIN: "logins",
        AccessEventType.PHOTO_VIEW: "photos_viewed",
        AccessEventType.VIDEO_PLAY: "videos_played",
        AccessEventType.ALBUM_VIEW: "albums_viewed",
        AccessEventType.PERSON_VIEW: "people_viewed",
    }

    def __init__(
        self,
        repository: FotosAccessEventRepository,
        media: FotosMediaService,
        albums: FotosAlbumService,
        people: FotosPersonService,
        authorization: AuthorizationService,
    ) -> None:
        self._repository = repository
        self._media = media
        self._albums = albums
        self._people = people
        self._authorization = authorization

    @staticmethod
    def _as_utc(value: datetime) -> datetime:
        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc)

    @staticmethod
    def _device_type(user_agent: str | None) -> str:
        agent = (user_agent or "").lower()

        for keyword, name in (
            ("android", "Android"),
            ("iphone", "iPhone"),
            ("ipad", "iPad"),
            ("windows", "Windows"),
            ("macintosh", "Mac"),
            ("linux", "Linux"),
        ):
            if keyword in agent:
                return name

        return "Desconhecido"

    def _validate_scope(
        self,
        user: AuthenticatedUser,
        organization_id: str | None,
        tenant_id: str | None,
        environment_id: str | None,
    ) -> dict[str, str]:
        if not all((
            organization_id,
            tenant_id,
            environment_id,
        )):
            raise HTTPException(
                status_code=400,
                detail="Escopo institucional incompleto.",
            )

        self._authorization.require_scope(
            user,
            organization_id=organization_id,
            tenant_id=tenant_id,
            environment_id=environment_id,
        )

        return {
            "organization_id": organization_id,
            "tenant_id": tenant_id,
            "environment_id": environment_id,
        }

    def record(
        self,
        payload: AccessEventCreate,
        user: AuthenticatedUser,
        user_agent: str | None = None,
    ) -> None:
        self._authorization.require_module_roles(
            user,
            module_key="fotos",
            allowed_roles={
                UserModuleRole.MANAGER,
                UserModuleRole.VIEWER,
            },
        )

        event_type = payload.event_type
        resource_id = (
            str(payload.resource_id)
            if payload.resource_id is not None
            else None
        )

        resource_name = None
        resource = None

        if resource_id is not None:
            if event_type in {
                AccessEventType.PHOTO_VIEW,
                AccessEventType.VIDEO_PLAY,
                AccessEventType.FAVORITE_ADD,
                AccessEventType.FAVORITE_REMOVE,
            }:
                resource = self._media.find_by_id(
                    resource_id,
                    user,
                )

                if (
                    event_type == AccessEventType.PHOTO_VIEW
                    and resource.media_type != "image"
                ):
                    raise HTTPException(
                        status_code=422,
                        detail="O recurso nao e uma fotografia.",
                    )

                if (
                    event_type == AccessEventType.VIDEO_PLAY
                    and resource.media_type != "video"
                ):
                    raise HTTPException(
                        status_code=422,
                        detail="O recurso nao e um video.",
                    )

                resource_name = resource.original_name

            elif event_type == AccessEventType.ALBUM_VIEW:
                resource = self._albums.find_by_id(
                    resource_id,
                    user,
                )
                resource_name = resource.name

            elif event_type == AccessEventType.PERSON_VIEW:
                resource = self._people.find_by_id(
                    resource_id,
                    user,
                )
                resource_name = resource.name

        if resource is not None:
            scope = self._validate_scope(
                user,
                resource.organization_id,
                resource.tenant_id,
                resource.environment_id,
            )
        else:
            scope = self._validate_scope(
                user,
                user.organization_id,
                user.tenant_id,
                user.environment_id,
            )

        event = FotosAccessEventModel(
            **scope,
            user_id=user.id,
            event_type=event_type.value,
            resource_id=resource_id,
            resource_name=resource_name,
            device_type=self._device_type(user_agent),
        )

        self._repository.add(event)

    def _query_scope(
        self,
        user: AuthenticatedUser,
        organization_id: str | None,
        tenant_id: str | None,
        environment_id: str | None,
        days: int,
    ) -> dict:
        self._authorization.require_module_roles(
            user,
            module_key="fotos",
            allowed_roles={UserModuleRole.MANAGER},
        )

        selected_environment = environment_id or user.environment_id

        if not selected_environment:
            raise HTTPException(
                status_code=400,
                detail="Selecione um ambiente.",
            )

        scope = self._repository.resolve_environment_scope(
            selected_environment,
        )

        if scope is None:
            raise HTTPException(
                status_code=404,
                detail="Ambiente nao encontrado.",
            )

        resolved_organization, resolved_tenant, resolved_environment = scope

        if (
            organization_id is not None
            and organization_id != resolved_organization
        ):
            raise HTTPException(
                status_code=403,
                detail="Organizacao incompativel com o ambiente.",
            )

        if (
            tenant_id is not None
            and tenant_id != resolved_tenant
        ):
            raise HTTPException(
                status_code=403,
                detail="Tenant incompativel com o ambiente.",
            )

        validated = self._validate_scope(
            user,
            resolved_organization,
            resolved_tenant,
            resolved_environment,
        )

        if not 1 <= days <= 30:
            raise HTTPException(
                status_code=422,
                detail="Periodo permitido: 1 a 30 dias.",
            )

        now = self._repository.utc_now()

        return {
            **validated,
            "period_start": now - timedelta(days=days),
            "period_end": now,
        }

    def list_events(
        self,
        user: AuthenticatedUser,
        *,
        organization_id: str | None = None,
        tenant_id: str | None = None,
        environment_id: str | None = None,
        days: int = 30,
        user_id: str | None = None,
        event_type: AccessEventType | None = None,
        page: int = 1,
        page_size: int = 50,
    ) -> AccessEventPage:
        scope = self._query_scope(
            user,
            organization_id,
            tenant_id,
            environment_id,
            days,
        )

        rows, total = self._repository.list_events(
            **scope,
            user_id=user_id,
            event_type=(
                event_type.value if event_type else None
            ),
            page=page,
            page_size=page_size,
        )

        items = [
            AccessEventResponse(
                id=event.id,
                user_id=event.user_id,
                user_name=user_name,
                event_type=event.event_type,
                resource_id=event.resource_id,
                resource_name=event.resource_name,
                device_type=event.device_type,
                created_at=self._as_utc(event.created_at),
            )
            for event, user_name in rows
        ]

        return AccessEventPage(
            items=items,
            page=page,
            page_size=page_size,
            total=total,
            total_pages=(total + page_size - 1) // page_size,
        )

    def summary(
        self,
        user: AuthenticatedUser,
        *,
        organization_id: str | None = None,
        tenant_id: str | None = None,
        environment_id: str | None = None,
        days: int = 30,
    ) -> AccessMonitoringSummary:
        scope = self._query_scope(
            user,
            organization_id,
            tenant_id,
            environment_id,
            days,
        )

        rows = self._repository.summarize_users(**scope)

        users: dict[str, AccessUserSummary] = {}

        recent_limit = self._as_utc(
            scope["period_end"] - timedelta(minutes=5)
        )

        for row in rows:
            first = self._as_utc(row.first_access)
            last = self._as_utc(row.last_access)

            if row.user_id not in users:
                users[row.user_id] = AccessUserSummary(
                    user_id=row.user_id,
                    user_name=row.user_name,
                    first_access=first,
                    last_access=last,
                )

            item = users[row.user_id]

            item.first_access = min(
                item.first_access,
                first,
            )
            item.last_access = max(
                item.last_access,
                last,
            )
            item.total_events += row.total_events

            counter = self.COUNTER_FIELDS.get(
                row.event_type
            )

            if counter:
                setattr(
                    item,
                    counter,
                    getattr(item, counter) + row.total_events,
                )

            item.recently_active = (
                item.last_access >= recent_limit
            )

        ordered = sorted(
            users.values(),
            key=lambda item: item.last_access,
            reverse=True,
        )

        totals = {
            field: sum(
                getattr(item, field)
                for item in ordered
            )
            for field in self.COUNTER_FIELDS.values()
        }

        daily_rows = self._repository.summarize_daily(
            **scope
        )

        daily_by_date = {
            str(row.date): AccessDailySummary(
                date=str(row.date),
                total_events=int(row.total_events or 0),
                active_users=int(row.active_users or 0),
                app_opens=int(row.app_opens or 0),
            )
            for row in daily_rows
        }

        brazil_timezone = timezone(timedelta(hours=-3))

        first_day = self._as_utc(
            scope["period_start"]
        ).astimezone(brazil_timezone).date()

        last_day = self._as_utc(
            scope["period_end"]
        ).astimezone(brazil_timezone).date()

        daily_activity = []
        current_day = first_day

        while current_day <= last_day:
            date_key = current_day.isoformat()

            daily_activity.append(
                daily_by_date.get(
                    date_key,
                    AccessDailySummary(date=date_key),
                )
            )

            current_day += timedelta(days=1)


        return AccessMonitoringSummary(
            period_start=self._as_utc(
                scope["period_start"]
            ),
            period_end=self._as_utc(
                scope["period_end"]
            ),
            total_users=len(ordered),
            recently_active_users=sum(
                item.recently_active
                for item in ordered
            ),
            total_events=sum(
                item.total_events
                for item in ordered
            ),
            users=ordered,
            daily_activity=daily_activity,
            **totals,
        )
