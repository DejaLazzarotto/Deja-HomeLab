"""Dependencias do monitoramento de acessos do VIVARO."""

from typing import Annotated

from fastapi import Depends

from deja_platform_api.authentication.authorization import (
    AuthorizationService,
)
from deja_platform_api.fotos.access_monitoring.repository import (
    FotosAccessEventRepository,
)
from deja_platform_api.fotos.access_monitoring.service import (
    FotosAccessMonitoringService,
)
from deja_platform_api.fotos.albums.dependencies import (
    FotosAlbumServiceDependency,
)
from deja_platform_api.fotos.media.dependencies import (
    DatabaseSession,
    FotosMediaServiceDependency,
)
from deja_platform_api.fotos.people.dependencies import (
    FotosPersonServiceDependency,
)


def get_access_monitoring_service(
    session: DatabaseSession,
    media: FotosMediaServiceDependency,
    albums: FotosAlbumServiceDependency,
    people: FotosPersonServiceDependency,
) -> FotosAccessMonitoringService:
    """Cria o servico de monitoramento para a requisicao."""

    return FotosAccessMonitoringService(
        repository=FotosAccessEventRepository(session),
        media=media,
        albums=albums,
        people=people,
        authorization=AuthorizationService(),
    )


AccessMonitoringServiceDependency = Annotated[
    FotosAccessMonitoringService,
    Depends(get_access_monitoring_service),
]
