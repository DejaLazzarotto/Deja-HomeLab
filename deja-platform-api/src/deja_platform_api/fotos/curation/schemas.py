"""Contratos da curadoria facial."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

FaceStatus = Literal["unknown", "suggested", "confirmed", "rejected"]


class FaceBox(BaseModel):
    x: float = Field(ge=0, lt=1)
    y: float = Field(ge=0, lt=1)
    width: float = Field(gt=0, le=1)
    height: float = Field(gt=0, le=1)

    @model_validator(mode="after")
    def inside_image(self) -> "FaceBox":
        if self.x + self.width > 1.000001 or self.y + self.height > 1.000001:
            raise ValueError("A marcação deve ficar dentro da imagem.")
        return self


class FaceCreate(FaceBox):
    person_id: str | None = None


class ReferenceCorrection(BaseModel):
    """Alteracoes solicitadas ao concluir uma correcao facial."""

    model_config = ConfigDict(extra="forbid")

    remove_media_link: bool = False
    replacement_face: FaceCreate | None = None
    teach: bool = False

    @model_validator(mode="after")
    def validate_correction(self) -> "ReferenceCorrection":
        if self.replacement_face is not None:
            person_id = self.replacement_face.person_id
            if not person_id or not person_id.strip():
                raise ValueError(
                    "Identifique a pessoa da nova marcacao facial."
                )

        if self.teach and self.replacement_face is None:
            raise ValueError(
                "Crie uma nova marcacao antes de ensinar a IA."
            )

        return self


class FaceIdentification(BaseModel):
    """Identificacao de uma marcacao existente."""

    model_config = ConfigDict(extra="forbid")

    face_id: str = Field(min_length=36, max_length=36)
    person_id: str = Field(min_length=36, max_length=36)


class CorrectionNewFace(FaceBox):
    """Nova marcacao preparada durante a revisao."""

    model_config = ConfigDict(extra="forbid")

    person_id: str = Field(min_length=36, max_length=36)
    teach: bool = False


class PhotographCorrection(BaseModel):
    """Conjunto de alteracoes da fotografia."""

    model_config = ConfigDict(extra="forbid")

    remove_media_link: bool = False

    removed_face_ids: list[str] = Field(
        default_factory=list,
    )

    identifications: list[FaceIdentification] = Field(
        default_factory=list,
    )

    new_faces: list[CorrectionNewFace] = Field(
        default_factory=list,
    )

    teach_face_ids: list[str] = Field(
        default_factory=list,
    )

    @model_validator(mode="after")
    def validate_operations(self) -> "PhotographCorrection":
        removed = set(self.removed_face_ids)
        identified = {item.face_id for item in self.identifications}
        taught = set(self.teach_face_ids)

        if (
            len(removed) != len(self.removed_face_ids)
            or len(identified) != len(self.identifications)
            or len(taught) != len(self.teach_face_ids)
        ):
            raise ValueError("Existem operacoes duplicadas.")

        if removed & (identified | taught):
            raise ValueError(
                "Um rosto removido nao pode ser identificado ou ensinado."
            )

        if any(len(face_id) != 36 for face_id in removed | taught):
            raise ValueError("Identificador facial invalido.")

        return self


class FaceDecision(BaseModel):
    person_id: str | None = None


class FaceResponse(FaceBox):
    model_config = ConfigDict(from_attributes=True)

    id: str
    media_id: str
    origin: Literal["detected", "manual"]
    status: FaceStatus
    person_id: str | None
    rejected_person_id: str | None
    confidence: float | None
    created_at: datetime


class FacePage(BaseModel):
    items: list[FaceResponse]
    page: int
    page_size: int
    total: int
    total_pages: int


class ReferenceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    face_id: str
    media_id: str
    person_id: str
    created_at: datetime


class ReferencePage(BaseModel):
    items: list[ReferenceResponse]
    page: int
    page_size: int
    total: int
    total_pages: int
