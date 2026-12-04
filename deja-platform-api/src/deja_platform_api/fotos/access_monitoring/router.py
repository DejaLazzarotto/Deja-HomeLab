"""Endpoints de monitoramento de acessos do VIVARO."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query, Request, Response
from fastapi import status

from deja_platform_api.authentication.schemas import AuthenticatedUser
from deja_platform_api.fotos.access_monitoring.dependencies import (
    AccessMonitoringServiceDependency,
)
from deja_platform_api.fotos.access_monitoring.schemas import (
    AccessEventCreate,
    AccessEventPage,
    AccessEventType,
    AccessMonitoringSummary,
)
from deja_platform_api.module_management.dependencies import (
    require_module,
    require_module_roles,
)
from deja_platform_api.user_management.models import UserModuleRole


router = APIRouter(
    prefix="/fotos/accesses",
    tags=["Deja Fotos - Acessos"],
    dependencies=[Depends(require_module("fotos"))],
)


AccessWriter = Annotated[
    AuthenticatedUser,
    Depends(
        require_module_roles(
            "fotos",
            UserModuleRole.MANAGER,
            UserModuleRole.VIEWER,
        )
    ),
]


AccessManager = Annotated[
    AuthenticatedUser,
    Depends(
        require_module_roles(
            "fotos",
            UserModuleRole.MANAGER,
        )
    ),
]


@router.post(
    "/events",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def record_event(
    payload: AccessEventCreate,
    request: Request,
    service: AccessMonitoringServiceDependency,
    current_user: AccessWriter,
) -> Response:
    """Registra uma atividade do usuario autenticado."""

    service.record(
        payload,
        current_user,
        user_agent=request.headers.get("user-agent"),
    )

    return Response(
        status_code=status.HTTP_204_NO_CONTENT,
    )


@router.get(
    "/events",
    response_model=AccessEventPage,
)
def list_events(
    service: AccessMonitoringServiceDependency,
    current_user: AccessManager,
    response: Response,
    organization_id: str | None = Query(default=None),
    tenant_id: str | None = Query(default=None),
    environment_id: str | None = Query(default=None),
    days: int = Query(default=30, ge=1, le=30),
    user_id: str | None = Query(default=None),
    event_type: AccessEventType | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=50, ge=1, le=200),
) -> AccessEventPage:
    """Consulta o historico de atividades do ambiente autorizado."""

    response.headers["Cache-Control"] = "no-store"

    return service.list_events(
        current_user,
        organization_id=organization_id,
        tenant_id=tenant_id,
        environment_id=environment_id,
        days=days,
        user_id=user_id,
        event_type=event_type,
        page=page,
        page_size=page_size,
    )


@router.get(
    "/summary",
    response_model=AccessMonitoringSummary,
)
def get_summary(
    service: AccessMonitoringServiceDependency,
    current_user: AccessManager,
    response: Response,
    organization_id: str | None = Query(default=None),
    tenant_id: str | None = Query(default=None),
    environment_id: str | None = Query(default=None),
    days: int = Query(default=30, ge=1, le=30),
) -> AccessMonitoringSummary:
    """Retorna os indicadores consolidados de acessos."""

    response.headers["Cache-Control"] = "no-store"

    return service.summary(
        current_user,
        organization_id=organization_id,
        tenant_id=tenant_id,
        environment_id=environment_id,
        days=days,
    )
