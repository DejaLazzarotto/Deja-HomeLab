"""Rotina de limpeza dos registros expirados de acesso ao Vivaro."""

import logging

from deja_platform_api.core.database import SessionLocal
from deja_platform_api.fotos.access_monitoring.repository import (
    FotosAccessEventRepository,
)

logger = logging.getLogger(__name__)


def main() -> int:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    try:
        with SessionLocal() as session:
            repository = FotosAccessEventRepository(session)

            deleted = repository.delete_expired_events()

            logger.info(
                "Vivaro: %s registros expirados removidos.",
                deleted,
            )

        return 0

    except Exception:
        logger.exception(
            "Falha na limpeza dos registros de acesso ao Vivaro."
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
