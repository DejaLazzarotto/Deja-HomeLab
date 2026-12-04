"""Schemas de monitoramento de acessos do VIVARO."""

from datetime import datetime
from enum import StrEnum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, model_validator


class AccessEventType(StrEnum):
    APP_OPEN = "app_open"
    LOGIN = "login"
    LOGOUT = "logout"
    PHOTO_VIEW = "photo_view"
    VIDEO_PLAY = "video_play"
    ALBUM_VIEW = "album_view"
    PERSON_VIEW = "person_view"
    DATES_VIEW = "dates_view"
    FAVORITE_ADD = "favorite_add"
    FAVORITE_REMOVE = "favorite_remove"


class AccessEventCreate(BaseModel):
    """Evento enviado pelo PWA."""

    model_config = ConfigDict(extra="forbid")

    event_type: AccessEventType
    resource_id: UUID | None = None

    @model_validator(mode="after")
    def validate_resource(self) -> "AccessEventCreate":
        resource_events = {
            AccessEventType.PHOTO_VIEW,
            AccessEventType.VIDEO_PLAY,
            AccessEventType.ALBUM_VIEW,
            AccessEventType.PERSON_VIEW,
            AccessEventType.FAVORITE_ADD,
            AccessEventType.FAVORITE_REMOVE,
        }

        if self.event_type in resource_events:
            if self.resource_id is None:
                raise ValueError("resource_id is required")
        elif self.resource_id is not None:
            raise ValueError("resource_id is not allowed")

        return self


class AccessEventResponse(BaseModel):
    """Evento apresentado no historico administrativo."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    user_id: str
    user_name: str
    event_type: AccessEventType
    resource_id: str | None = None
    resource_name: str | None = None
    device_type: str | None = None
    created_at: datetime


class AccessEventPage(BaseModel):
    """Historico paginado de eventos."""

    items: list[AccessEventResponse]
    page: int
    page_size: int
    total: int
    total_pages: int


class AccessUserSummary(BaseModel):
    """Resumo individual de atividade."""

    user_id: str
    user_name: str
    first_access: datetime
    last_access: datetime
    total_events: int = 0
    app_opens: int = 0
    logins: int = 0
    photos_viewed: int = 0
    videos_played: int = 0
    albums_viewed: int = 0
    people_viewed: int = 0
    recently_active: bool = False


class AccessDailySummary(BaseModel):
    """Resumo diario de atividade."""

    date: str
    total_events: int = 0
    active_users: int = 0
    app_opens: int = 0


class AccessMonitoringSummary(BaseModel):
    """Resumo administrativo do periodo monitorado."""

    period_start: datetime
    period_end: datetime
    total_users: int = 0
    recently_active_users: int = 0
    total_events: int = 0
    app_opens: int = 0
    logins: int = 0
    photos_viewed: int = 0
    videos_played: int = 0
    albums_viewed: int = 0
    people_viewed: int = 0
    users: list[AccessUserSummary]
    daily_activity: list[AccessDailySummary]
