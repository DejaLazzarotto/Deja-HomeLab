"""Consultas paginadas de rostos e referências."""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from deja_platform_api.fotos.curation.models import FotosFaceModel, FotosFaceReferenceModel
from deja_platform_api.fotos.people.models import FotosPersonModel


class FotosFaceRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get(self, face_id: str) -> FotosFaceModel | None:
        return self.session.get(FotosFaceModel, face_id)

    def rotate_faces(
        self,
        media_id: str,
        environment_id: str,
        degrees: int,
    ) -> int:
        """Reposiciona todas as faces sem confirmar a transação."""

        from deja_platform_api.fotos.media.rotation_geometry import (
            rotate_face_box,
        )

        faces = self.all_faces_for_rotation(
            media_id,
            environment_id,
        )

        for face in faces:
            face.x, face.y, face.width, face.height = rotate_face_box(
                face.x,
                face.y,
                face.width,
                face.height,
                degrees,
            )

        self.session.flush()

        return len(faces)
    def all_faces_for_rotation(
        self,
        media_id: str,
        environment_id: str,
    ) -> list[FotosFaceModel]:
        """Retorna as faces da fotografia para atualização geométrica."""

        statement = select(FotosFaceModel).where(
            FotosFaceModel.media_id == media_id,
            FotosFaceModel.environment_id == environment_id,
        )

        return list(self.session.scalars(statement).all())
    def list_faces(
        self, media_id: str, environment_id: str, *, page: int, page_size: int
    ) -> tuple[list[FotosFaceModel], int]:
        where = (
            FotosFaceModel.media_id == media_id,
            FotosFaceModel.environment_id == environment_id,
        )
        total = self.session.scalar(select(func.count(FotosFaceModel.id)).where(*where)) or 0
        items = self.session.scalars(
            select(FotosFaceModel)
            .where(*where)
            .order_by(FotosFaceModel.created_at, FotosFaceModel.id)
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()
        return list(items), total

    def all_for_media(self, media_id: str, environment_id: str) -> list[FotosFaceModel]:
        return list(
            self.session.scalars(
                select(FotosFaceModel).where(
                    FotosFaceModel.media_id == media_id,
                    FotosFaceModel.environment_id == environment_id,
                )
            ).all()
        )

    def list_references(
        self,
        environment_id: str,
        *,
        person_id: str | None = None,
        page: int = 1,
        page_size: int = 50,
    ) -> tuple[list[FotosFaceReferenceModel], int]:
        where = [FotosFaceReferenceModel.environment_id == environment_id]
        if person_id:
            where.append(FotosFaceReferenceModel.person_id == person_id)
        total = (
            self.session.scalar(select(func.count(FotosFaceReferenceModel.id)).where(*where)) or 0
        )
        items = self.session.scalars(
            select(FotosFaceReferenceModel)
            .where(*where)
            .order_by(FotosFaceReferenceModel.created_at, FotosFaceReferenceModel.id)
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()
        return list(items), total

    def all_references(self, environment_id: str) -> list[FotosFaceReferenceModel]:
        return list(
            self.session.scalars(
                select(FotosFaceReferenceModel)
                .join(FotosPersonModel, FotosFaceReferenceModel.person_id == FotosPersonModel.id)
                .where(
                    FotosFaceReferenceModel.environment_id == environment_id,
                    FotosPersonModel.environment_id == environment_id,
                    FotosPersonModel.organization_id == FotosFaceReferenceModel.organization_id,
                    FotosPersonModel.tenant_id == FotosFaceReferenceModel.tenant_id,
                    FotosPersonModel.active.is_(True),
                )
                .order_by(FotosFaceReferenceModel.id)
            ).all()
        )

    def has_other_confirmed_face(
        self,
        face: FotosFaceModel,
    ) -> bool:
        """Verifica outras marcacoes confirmadas da mesma pessoa na midia."""
        if not face.person_id:
            return False

        statement = (
            select(FotosFaceModel.id)
            .where(
                FotosFaceModel.id != face.id,
                FotosFaceModel.media_id == face.media_id,
                FotosFaceModel.person_id == face.person_id,
                FotosFaceModel.status == "confirmed",
                FotosFaceModel.organization_id == face.organization_id,
                FotosFaceModel.tenant_id == face.tenant_id,
                FotosFaceModel.environment_id == face.environment_id,
            )
            .limit(1)
        )

        return self.session.scalar(statement) is not None

    def reference_for_face(self, face_id: str) -> FotosFaceReferenceModel | None:
        return self.session.scalar(
            select(FotosFaceReferenceModel).where(FotosFaceReferenceModel.face_id == face_id)
        )

    def add(self, item: FotosFaceModel | FotosFaceReferenceModel) -> None:
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)

    def save(self) -> None:
        self.session.commit()

    def delete(self, item: FotosFaceModel | FotosFaceReferenceModel) -> None:
        self.session.delete(item)
        self.session.commit()

    def stage(self, item: FotosFaceModel | FotosFaceReferenceModel) -> None:
        """Prepara a gravação sem confirmar a transação."""
        self.session.add(item)
        self.session.flush()
