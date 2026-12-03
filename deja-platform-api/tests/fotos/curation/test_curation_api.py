"""Contratos de marcação, revisão, escopo e referências faciais."""

from io import BytesIO
from pathlib import Path
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from deja_platform_api.core.config import Settings
from deja_platform_api.fotos.curation import engine
from deja_platform_api.fotos.curation.models import FotosFaceModel
from deja_platform_api.fotos.curation.service import same_face_box
from tests.authentication.test_authentication_api import create_environment, create_user
from tests.authentication.test_user_authorization_api import authorization_headers
from tests.fotos.media.test_media_api import upload_image, upload_video
from tests.fotos.people.test_people_api import create_person

CURATION = "/api/fotos/curation"


def test_detected_box_overlapping_a_larger_manual_box_is_the_same_face() -> None:
    manual = FotosFaceModel(x=0.20, y=0.25, width=0.50, height=0.65)
    assert same_face_box(manual, (0.26, 0.30, 0.41, 0.55))
    assert not same_face_box(manual, (0.72, 0.30, 0.20, 0.20))


def image_bytes() -> bytes:
    image = Image.new("RGB", (120, 120))
    image.putdata([(x * 2, y * 2, (x + y) % 256) for y in range(120) for x in range(120)])
    output = BytesIO()
    image.save(output, format="JPEG")
    return output.getvalue()


def ready_image(
    client: TestClient, env: str, headers: dict, *, content: bytes | None = None
) -> str:
    upload = upload_image(
        client, environment_id=env, album_id=None, headers=headers,
        content=content if content is not None else image_bytes(),
    )
    assert upload.status_code == 201, upload.text
    media_id = upload.json()["id"]
    processed = client.post(f"/api/fotos/media/{media_id}/process", headers=headers)
    assert processed.status_code == 200, processed.text
    return media_id


def ready_video(client: TestClient, env: str, headers: dict) -> str:
    upload = upload_video(
        client, environment_id=env, album_id=None, headers=headers,
    )
    assert upload.status_code == 201, upload.text
    media_id = upload.json()["id"]
    processed = client.post(f"/api/fotos/media/{media_id}/process", headers=headers)
    assert processed.status_code == 200, processed.text
    return media_id


def test_video_rejects_facial_detection(
    client: TestClient,
    media_context: tuple,
) -> None:
    _, _, environment, _, headers = media_context
    media_id = ready_video(client, environment, headers)

    response = client.post(
        f"{CURATION}/media/{media_id}/detect",
        headers=headers,
    )

    assert response.status_code == 409
    assert response.json()["error"] == "fotos_face_invalid"


def test_video_rejects_manual_face_marking(
    client: TestClient,
    media_context: tuple,
) -> None:
    _, _, environment, _, headers = media_context
    media_id = ready_video(client, environment, headers)

    response = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={"x": 0.1, "y": 0.1, "width": 0.5, "height": 0.5},
        headers=headers,
    )

    assert response.status_code == 409
    assert response.json()["error"] == "fotos_face_invalid"


def test_video_rejects_teaching_legacy_face(
    client: TestClient,
    media_context: tuple,
    test_session_factory,
) -> None:
    organization, tenant, environment, _, headers = media_context
    person = create_person(client, environment, headers, name="Pessoa do vídeo")
    media_id = ready_video(client, environment, headers)

    face = FotosFaceModel(
        id=str(uuid4()),
        media_id=media_id,
        organization_id=organization,
        tenant_id=tenant,
        environment_id=environment,
        x=0.1,
        y=0.1,
        width=0.5,
        height=0.5,
        origin="manual",
        status="confirmed",
        person_id=person["id"],
    )

    with test_session_factory() as session:
        session.add(face)
        session.commit()

    response = client.post(f"{CURATION}/faces/{face.id}/teach", headers=headers)

    assert response.status_code == 409
    assert response.json()["error"] == "fotos_face_invalid"


def test_real_engine_rejects_a_nonface_reference(tmp_path: Path) -> None:
    blank = tmp_path / "blank.png"
    Image.new("RGB", (128, 128), "white").save(blank)
    assert engine.detect(blank, Path("models/fotos")) == []
    pattern = Image.new("RGB", (128, 128))
    pattern.putdata([(x * 2, y * 2, (x ^ y) * 2) for y in range(128) for x in range(128)])
    reference = tmp_path / "reference.webp"
    pattern.save(reference, format="WEBP", lossless=True)
    assert engine.suggest(pattern, [("known-person", reference)], Path("models/fotos")) is None


def test_manual_marking_review_teaching_and_pagination(
    client: TestClient,
    media_context: tuple,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context
    person = create_person(client, environment, headers, name="Katia")
    media_id = ready_image(client, environment, headers)
    payload = {"x": 0.1, "y": 0.1, "width": 0.5, "height": 0.5, "person_id": person["id"]}
    created = client.post(f"{CURATION}/media/{media_id}/faces", json=payload, headers=headers)
    assert created.status_code == 201, created.text
    face = created.json()
    assert face["status"] == "confirmed"
    assert face["origin"] == "manual"
    assert (
        client.get(f"/api/fotos/people/{person['id']}/media", headers=headers).json()["total"] == 1
    )
    assert (
        client.get(f"{CURATION}/media", params={"person_id": person["id"]}, headers=headers)
        .json()["total"]
        == 1
    )
    invalid = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={"x": 0.9, "y": 0.9, "width": 0.5, "height": 0.5},
        headers=headers,
    )
    assert invalid.status_code == 422

    monkeypatch.setattr(engine, "validate_reference", lambda crop, models_dir: True)
    taught = client.post(f"{CURATION}/faces/{face['id']}/teach", headers=headers)
    assert taught.status_code == 200, taught.text
    assert taught.json()["media_id"] == media_id
    assert taught.json()["face_id"] == face["id"]
    assert (
        client.post(f"{CURATION}/faces/{face['id']}/teach", headers=headers).json()["id"]
        == taught.json()["id"]
    )
    references = client.get(
        f"{CURATION}/people/{person['id']}/references",
        params={"page": 1, "page_size": 1},
        headers=headers,
    )
    assert references.json()["total"] == 1
    reference = references.json()["items"][0]
    assert reference["media_id"] == media_id
    assert reference["face_id"] == face["id"]
    assert reference["person_id"] == person["id"]
    assert (
        client.get(
            f"{CURATION}/references/{taught.json()['id']}/image", headers=headers
        ).status_code
        == 200
    )
    listed = client.get(
        f"{CURATION}/media/{media_id}/faces",
        params={"page": 1, "page_size": 1},
        headers=headers,
    )
    assert listed.json()["total"] == 1
    assert (
        client.delete(
            f"/api/fotos/people/{person['id']}/media/{media_id}", headers=headers
        ).status_code
        == 409
    )
    assert client.delete(f"{CURATION}/faces/{face['id']}", headers=headers).status_code == 204
    assert (
        client.get(f"{CURATION}/people/{person['id']}/references", headers=headers).json()["total"]
        == 0
    )
    # A remoção da caixa não apaga vínculos já confirmados ou anteriores.
    assert (
        client.get(f"/api/fotos/people/{person['id']}/media", headers=headers).json()["total"] == 1
    )


def test_detect_suggest_reject_and_scope(
    client: TestClient,
    test_settings: Settings,
    media_context: tuple,
    monkeypatch,
) -> None:
    org, tenant, environment, _, admin = media_context
    person = create_person(client, environment, admin, name="Maria")
    media_id = ready_image(client, environment, admin)
    seed = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={"x": 0.05, "y": 0.05, "width": 0.4, "height": 0.4, "person_id": person["id"]},
        headers=admin,
    )
    assert seed.status_code == 201, seed.text
    monkeypatch.setattr(engine, "validate_reference", lambda crop, models_dir: True)
    taught = client.post(f"{CURATION}/faces/{seed.json()['id']}/teach", headers=admin)
    assert taught.status_code == 200
    reference_id = taught.json()["id"]
    monkeypatch.setattr(engine, "detect", lambda path, models_dir: [(0.55, 0.55, 0.4, 0.4)])
    monkeypatch.setattr(engine, "suggest", lambda crop, refs, models_dir: (person["id"], 0.82))
    detected = client.post(f"{CURATION}/media/{media_id}/detect", headers=admin)
    assert detected.status_code == 200, detected.text
    face = detected.json()[0]
    assert face["status"] == "suggested"
    assert client.post(f"{CURATION}/media/{media_id}/detect", headers=admin).json() == []
    assert (
        client.get(
            f"{CURATION}/summary", params={"environment_id": environment}, headers=admin
        ).json()["pending"]
        == 1
    )
    rejected = client.post(f"{CURATION}/faces/{face['id']}/reject", headers=admin)
    assert rejected.json()["status"] == "rejected"
    assert rejected.json()["person_id"] is None
    assert (
        client.post(
            f"{CURATION}/faces/{face['id']}/confirm",
            json={"person_id": person["id"]},
            headers=admin,
        ).json()["status"]
        == "confirmed"
    )

    other = create_environment(client, tenant, name="Outro ambiente")
    other_person = create_person(client, str(other["id"]), admin, name="Outra")
    mismatch = client.post(
        f"{CURATION}/faces/{face['id']}/confirm",
        json={"person_id": other_person["id"]},
        headers=admin,
    )
    assert mismatch.status_code == 409
    viewer = create_user(
        client,
        org,
        tenant_id=tenant,
        environment_id=environment,
        email="viewer.faces@deja.com",
        role="viewer",
        module_access={"fotos": "viewer"},
    )
    headers = authorization_headers(test_settings, viewer)
    assert client.get(f"{CURATION}/media/{media_id}/faces", headers=headers).status_code == 200
    assert client.post(f"{CURATION}/media/{media_id}/detect", headers=headers).status_code == 403
    assert (
        client.get(
            f"{CURATION}/people/{other_person['id']}/references", headers=headers
        ).status_code
        == 403
    )
    assert (
        client.get(
            f"{CURATION}/media", params={"environment_id": str(other["id"])}, headers=headers
        ).status_code
        == 403
    )
    assert client.delete(f"/api/fotos/people/{person['id']}", headers=admin).status_code == 204
    remaining = client.get(f"{CURATION}/media/{media_id}/faces", headers=admin).json()["items"]
    assert all(face["status"] == "unknown" and face["person_id"] is None for face in remaining)
    assert (
        client.get(f"{CURATION}/references/{reference_id}/image", headers=admin).status_code == 404
    )


def test_analysis_rechecks_existing_unknown_after_teaching(
    client: TestClient,
    media_context: tuple,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context
    person = create_person(client, environment, headers, name="Máximo")
    taught_media = ready_image(client, environment, headers)
    seed = client.post(
        f"{CURATION}/media/{taught_media}/faces",
        json={"x": 0.05, "y": 0.05, "width": 0.4, "height": 0.4,
              "person_id": person["id"]},
        headers=headers,
    )
    assert seed.status_code == 201
    monkeypatch.setattr(engine, "validate_reference", lambda crop, models_dir: True)
    assert client.post(
        f"{CURATION}/faces/{seed.json()['id']}/teach", headers=headers
    ).status_code == 200

    alternate = BytesIO()
    Image.new("RGB", (120, 120), "purple").save(alternate, format="JPEG")
    other_media = ready_image(client, environment, headers, content=alternate.getvalue())
    unknown = client.post(
        f"{CURATION}/media/{other_media}/faces",
        json={"x": 0.05, "y": 0.05, "width": 0.4, "height": 0.4},
        headers=headers,
    )
    assert unknown.status_code == 201
    face_id = unknown.json()["id"]
    monkeypatch.setattr(engine, "detect", lambda path, models_dir: [(0.05, 0.05, 0.4, 0.4)])
    monkeypatch.setattr(engine, "suggest", lambda crop, refs, models_dir: (person["id"], 0.82))

    analysed = client.post(f"{CURATION}/media/{other_media}/detect", headers=headers)
    assert analysed.status_code == 200, analysed.text
    assert len(analysed.json()) == 1
    assert analysed.json()[0]["id"] == face_id
    assert analysed.json()[0]["status"] == "suggested"
    assert analysed.json()[0]["person_id"] == person["id"]
    listed = client.get(f"{CURATION}/media/{other_media}/faces", headers=headers).json()
    assert listed["total"] == 1
    assert listed["items"][0]["status"] == "suggested"
    assert client.post(f"{CURATION}/media/{other_media}/detect", headers=headers).json() == []
    rejected = client.post(f"{CURATION}/faces/{face_id}/reject", headers=headers)
    assert rejected.status_code == 200
    assert client.post(f"{CURATION}/media/{other_media}/detect", headers=headers).json() == []
    final = client.get(f"{CURATION}/media/{other_media}/faces", headers=headers).json()
    assert final["total"] == 1
    assert final["items"][0]["status"] == "rejected"


def test_correct_wrong_face_reference(
    client: TestClient,
    media_context: tuple,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers, name="Pessoa incorreta"
    )
    correct = create_person(
        client, environment, headers, name="Pessoa correta"
    )
    other = create_person(
        client, environment, headers, name="Outra pessoa"
    )

    media_id = ready_image(client, environment, headers)

    box = {
        "x": 0.05,
        "y": 0.05,
        "width": 0.4,
        "height": 0.4,
    }

    created = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={**box, "person_id": wrong["id"]},
        headers=headers,
    )
    assert created.status_code == 201, created.text
    wrong_face = created.json()

    another = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.55,
            "y": 0.55,
            "width": 0.4,
            "height": 0.4,
            "person_id": other["id"],
        },
        headers=headers,
    )
    assert another.status_code == 201, another.text
    other_face = another.json()

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    taught = client.post(
        f"{CURATION}/faces/{wrong_face['id']}/teach",
        headers=headers,
    )
    assert taught.status_code == 200, taught.text
    reference_id = taught.json()["id"]

    removed = client.delete(
        f"{CURATION}/references/{reference_id}/correction",
        params={"remove_media_link": "true"},
        headers=headers,
    )
    assert removed.status_code == 204, removed.text

    references = client.get(
        f"{CURATION}/people/{wrong['id']}/references",
        headers=headers,
    )
    assert references.status_code == 200
    assert references.json()["total"] == 0

    old_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert old_image.status_code == 404

    wrong_media = client.get(
        f"/api/fotos/people/{wrong['id']}/media",
        headers=headers,
    )
    assert wrong_media.status_code == 200
    assert wrong_media.json()["total"] == 0

    remaining = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert remaining.status_code == 200
    assert remaining.json()["total"] == 1
    assert remaining.json()["items"][0]["id"] == other_face["id"]
    assert remaining.json()["items"][0]["person_id"] == other["id"]

    photo = client.get(
        f"/api/fotos/media/{media_id}/preview",
        headers=headers,
    )
    assert photo.status_code == 200

    redrawn = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={**box, "person_id": correct["id"]},
        headers=headers,
    )
    assert redrawn.status_code == 201, redrawn.text

    new_reference = client.post(
        f"{CURATION}/faces/{redrawn.json()['id']}/teach",
        headers=headers,
    )
    assert new_reference.status_code == 200, new_reference.text
    assert new_reference.json()["person_id"] == correct["id"]
    assert new_reference.json()["media_id"] == media_id

    correct_media = client.get(
        f"/api/fotos/people/{correct['id']}/media",
        headers=headers,
    )
    assert correct_media.status_code == 200
    assert correct_media.json()["total"] == 1


def test_correction_preserves_link_with_other_confirmed_face(
    client: TestClient,
    media_context: tuple,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context

    person = create_person(
        client, environment, headers, name="Pessoa com dois rostos"
    )

    media_id = ready_image(client, environment, headers)

    first = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.05,
            "y": 0.05,
            "width": 0.4,
            "height": 0.4,
            "person_id": person["id"],
        },
        headers=headers,
    )
    assert first.status_code == 201, first.text

    second = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.55,
            "y": 0.55,
            "width": 0.4,
            "height": 0.4,
            "person_id": person["id"],
        },
        headers=headers,
    )
    assert second.status_code == 201, second.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    first_reference = client.post(
        f"{CURATION}/faces/{first.json()['id']}/teach",
        headers=headers,
    )
    assert first_reference.status_code == 200

    second_reference = client.post(
        f"{CURATION}/faces/{second.json()['id']}/teach",
        headers=headers,
    )
    assert second_reference.status_code == 200

    removed = client.delete(
        f"{CURATION}/references/{first_reference.json()['id']}/correction",
        params={"remove_media_link": "true"},
        headers=headers,
    )
    assert removed.status_code == 204, removed.text

    linked = client.get(
        f"/api/fotos/people/{person['id']}/media",
        headers=headers,
    )
    assert linked.status_code == 200
    assert linked.json()["total"] == 1

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0]["id"] == second.json()["id"]

    references = client.get(
        f"{CURATION}/people/{person['id']}/references",
        headers=headers,
    )
    assert references.json()["total"] == 1
    assert references.json()["items"][0]["id"] == second_reference.json()["id"]

    preview = client.get(
        f"{CURATION}/references/{second_reference.json()['id']}/image",
        headers=headers,
    )
    assert preview.status_code == 200


def test_correction_preserves_media_link_by_default(
    client: TestClient,
    media_context: tuple,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context

    person = create_person(
        client, environment, headers, name="Pessoa com vinculo preservado"
    )

    media_id = ready_image(client, environment, headers)

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.05,
            "y": 0.05,
            "width": 0.4,
            "height": 0.4,
            "person_id": person["id"],
        },
        headers=headers,
    )
    assert face.status_code == 201

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=headers,
    )
    assert reference.status_code == 200

    removed = client.delete(
        f"{CURATION}/references/{reference.json()['id']}/correction",
        headers=headers,
    )
    assert removed.status_code == 204

    linked = client.get(
        f"/api/fotos/people/{person['id']}/media",
        headers=headers,
    )
    assert linked.status_code == 200
    assert linked.json()["total"] == 1

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert faces.json()["total"] == 0

    references = client.get(
        f"{CURATION}/people/{person['id']}/references",
        headers=headers,
    )
    assert references.json()["total"] == 0


def test_correction_requires_manager_permission(
    client: TestClient,
    test_settings: Settings,
    media_context: tuple,
    monkeypatch,
) -> None:
    org, tenant, environment, _, admin = media_context

    person = create_person(
        client, environment, admin, name="Pessoa protegida"
    )

    media_id = ready_image(client, environment, admin)

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.05,
            "y": 0.05,
            "width": 0.4,
            "height": 0.4,
            "person_id": person["id"],
        },
        headers=admin,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=admin,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    viewer = create_user(
        client,
        org,
        tenant_id=tenant,
        environment_id=environment,
        email="viewer.correction@deja.com",
        role="viewer",
        module_access={"fotos": "viewer"},
    )

    viewer_headers = authorization_headers(
        test_settings, viewer
    )

    denied = client.delete(
        f"{CURATION}/references/{reference_id}/correction",
        params={"remove_media_link": "true"},
        headers=viewer_headers,
    )
    assert denied.status_code == 403, denied.text

    references = client.get(
        f"{CURATION}/people/{person['id']}/references",
        headers=admin,
    )
    assert references.status_code == 200
    assert references.json()["total"] == 1
    assert references.json()["items"][0]["id"] == reference_id

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=admin,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0]["id"] == face.json()["id"]

    linked = client.get(
        f"/api/fotos/people/{person['id']}/media",
        headers=admin,
    )
    assert linked.status_code == 200
    assert linked.json()["total"] == 1

    preview = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=admin,
    )
    assert preview.status_code == 200


def test_correction_preserves_environment_isolation(
    client: TestClient,
    test_settings: Settings,
    media_context: tuple,
    monkeypatch,
) -> None:
    org, tenant, environment, _, admin = media_context

    other_environment = create_environment(
        client, tenant, name="Ambiente isolado"
    )
    other_environment_id = str(other_environment["id"])

    person = create_person(
        client,
        other_environment_id,
        admin,
        name="Pessoa de outro ambiente",
    )

    media_id = ready_image(
        client, other_environment_id, admin
    )

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.05,
            "y": 0.05,
            "width": 0.4,
            "height": 0.4,
            "person_id": person["id"],
        },
        headers=admin,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=admin,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    manager = create_user(
        client,
        org,
        tenant_id=tenant,
        environment_id=environment,
        email="manager.isolated.correction@deja.com",
        role="viewer",
        module_access={"fotos": "manager"},
    )

    manager_headers = authorization_headers(
        test_settings, manager
    )

    denied = client.delete(
        f"{CURATION}/references/{reference_id}/correction",
        params={"remove_media_link": "true"},
        headers=manager_headers,
    )
    assert denied.status_code == 403, denied.text

    references = client.get(
        f"{CURATION}/people/{person['id']}/references",
        headers=admin,
    )
    assert references.status_code == 200
    assert references.json()["total"] == 1
    assert references.json()["items"][0]["id"] == reference_id

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=admin,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0]["id"] == face.json()["id"]

    linked = client.get(
        f"/api/fotos/people/{person['id']}/media",
        headers=admin,
    )
    assert linked.status_code == 200
    assert linked.json()["total"] == 1

    preview = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=admin,
    )
    assert preview.status_code == 200


def test_conclude_reference_correction_atomically(
    client: TestClient,
    media_context: tuple,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers, name="Referencia incorreta"
    )
    correct = create_person(
        client, environment, headers, name="Referencia correta"
    )
    other = create_person(
        client, environment, headers, name="Referencia preservada"
    )

    media_id = ready_image(client, environment, headers)

    box = {
        "x": 0.05,
        "y": 0.05,
        "width": 0.4,
        "height": 0.4,
    }

    wrong_face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={**box, "person_id": wrong["id"]},
        headers=headers,
    )
    assert wrong_face.status_code == 201, wrong_face.text

    other_face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.55,
            "y": 0.55,
            "width": 0.4,
            "height": 0.4,
            "person_id": other["id"],
        },
        headers=headers,
    )
    assert other_face.status_code == 201, other_face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    original_reference = client.post(
        f"{CURATION}/faces/{wrong_face.json()['id']}/teach",
        headers=headers,
    )
    assert original_reference.status_code == 200

    preserved_reference = client.post(
        f"{CURATION}/faces/{other_face.json()['id']}/teach",
        headers=headers,
    )
    assert preserved_reference.status_code == 200

    reference_id = original_reference.json()["id"]

    photo_before = client.get(
        f"/api/fotos/media/{media_id}/preview",
        headers=headers,
    )
    assert photo_before.status_code == 200

    corrected = client.post(
        f"{CURATION}/references/{reference_id}/correction",
        json={
            "remove_media_link": True,
            "replacement_face": {
                **box,
                "person_id": correct["id"],
            },
            "teach": True,
        },
        headers=headers,
    )
    assert corrected.status_code == 204, corrected.text

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 2

    faces_by_person = {
        face["person_id"]: face
        for face in faces.json()["items"]
    }

    assert wrong["id"] not in faces_by_person
    assert correct["id"] in faces_by_person
    assert other["id"] in faces_by_person

    assert (
        faces_by_person[other["id"]]["id"]
        == other_face.json()["id"]
    )
    assert faces_by_person[correct["id"]]["status"] == "confirmed"
    assert faces_by_person[correct["id"]]["origin"] == "manual"

    for coordinate, value in box.items():
        assert faces_by_person[correct["id"]][coordinate] == value

    for person, expected_total in (
        (wrong, 0),
        (correct, 1),
        (other, 1),
    ):
        linked = client.get(
            f"/api/fotos/people/{person['id']}/media",
            headers=headers,
        )
        assert linked.status_code == 200
        assert linked.json()["total"] == expected_total

        references = client.get(
            f"{CURATION}/people/{person['id']}/references",
            headers=headers,
        )
        assert references.status_code == 200
        assert references.json()["total"] == expected_total

        if person["id"] == correct["id"]:
            new_reference = references.json()["items"][0]

            assert new_reference["media_id"] == media_id
            assert (
                new_reference["face_id"]
                == faces_by_person[correct["id"]]["id"]
            )

            assert client.get(
                f"{CURATION}/references/{new_reference['id']}/image",
                headers=headers,
            ).status_code == 200

    assert client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    ).status_code == 404

    preserved_id = preserved_reference.json()["id"]

    assert client.get(
        f"{CURATION}/references/{preserved_id}/image",
        headers=headers,
    ).status_code == 200

    photo_after = client.get(
        f"/api/fotos/media/{media_id}/preview",
        headers=headers,
    )
    assert photo_after.status_code == 200
    assert photo_after.content == photo_before.content


def test_reference_correction_preserves_original_when_teaching_fails(
    client: TestClient,
    media_context: tuple,
    test_settings: Settings,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers, name="Pessoa original"
    )
    correct = create_person(
        client, environment, headers, name="Pessoa substituta"
    )

    media_id = ready_image(client, environment, headers)

    box = {
        "x": 0.05,
        "y": 0.05,
        "width": 0.4,
        "height": 0.4,
    }

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={**box, "person_id": wrong["id"]},
        headers=headers,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=headers,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    original_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert original_image.status_code == 200

    files_before = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }
    assert files_before

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: False,
    )

    rejected = client.post(
        f"{CURATION}/references/{reference_id}/correction",
        json={
            "remove_media_link": True,
            "replacement_face": {
                **box,
                "person_id": correct["id"],
            },
            "teach": True,
        },
        headers=headers,
    )

    assert rejected.status_code == 409, rejected.text
    assert rejected.json()["error"] == "fotos_face_invalid"

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0] == face.json()

    original_references = client.get(
        f"{CURATION}/people/{wrong['id']}/references",
        headers=headers,
    )
    assert original_references.status_code == 200
    assert original_references.json()["total"] == 1
    assert original_references.json()["items"][0]["id"] == reference_id

    new_references = client.get(
        f"{CURATION}/people/{correct['id']}/references",
        headers=headers,
    )
    assert new_references.status_code == 200
    assert new_references.json()["total"] == 0

    for person, expected in ((wrong, 1), (correct, 0)):
        linked = client.get(
            f"/api/fotos/people/{person['id']}/media",
            headers=headers,
        )
        assert linked.status_code == 200
        assert linked.json()["total"] == expected

    preserved_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert preserved_image.status_code == 200
    assert preserved_image.content == original_image.content

    files_after = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }

    assert files_after == files_before


def test_reference_correction_rolls_back_when_commit_fails(
    client: TestClient,
    media_context: tuple,
    test_settings: Settings,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers, name="Pessoa original"
    )
    correct = create_person(
        client, environment, headers, name="Pessoa substituta"
    )

    media_id = ready_image(client, environment, headers)

    box = {
        "x": 0.05,
        "y": 0.05,
        "width": 0.4,
        "height": 0.4,
    }

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={**box, "person_id": wrong["id"]},
        headers=headers,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=headers,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    original_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert original_image.status_code == 200

    files_before = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }
    assert files_before

    from sqlalchemy.orm import Session

    def fail_commit(self):
        raise RuntimeError("Falha simulada durante o commit.")

    with monkeypatch.context() as patch:
        patch.setattr(Session, "commit", fail_commit)

        with TestClient(
            client.app,
            raise_server_exceptions=False,
        ) as failure_client:
            rejected = failure_client.post(
                f"{CURATION}/references/{reference_id}/correction",
                json={
                    "remove_media_link": True,
                    "replacement_face": {
                        **box,
                        "person_id": correct["id"],
                    },
                    "teach": True,
                },
                headers=headers,
            )

    assert rejected.status_code == 500, rejected.text

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0] == face.json()

    original_references = client.get(
        f"{CURATION}/people/{wrong['id']}/references",
        headers=headers,
    )
    assert original_references.status_code == 200
    assert original_references.json()["total"] == 1
    assert original_references.json()["items"][0]["id"] == reference_id

    new_references = client.get(
        f"{CURATION}/people/{correct['id']}/references",
        headers=headers,
    )
    assert new_references.status_code == 200
    assert new_references.json()["total"] == 0

    for person, expected in ((wrong, 1), (correct, 0)):
        linked = client.get(
            f"/api/fotos/people/{person['id']}/media",
            headers=headers,
        )
        assert linked.status_code == 200
        assert linked.json()["total"] == expected

    preserved_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert preserved_image.status_code == 200
    assert preserved_image.content == original_image.content

    files_after = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }

    assert files_after == files_before


def test_reference_correction_rolls_back_when_file_write_fails(
    client: TestClient,
    media_context: tuple,
    test_settings: Settings,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers, name="Pessoa original"
    )
    correct = create_person(
        client, environment, headers, name="Pessoa substituta"
    )

    media_id = ready_image(client, environment, headers)

    box = {
        "x": 0.05,
        "y": 0.05,
        "width": 0.4,
        "height": 0.4,
    }

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={**box, "person_id": wrong["id"]},
        headers=headers,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=headers,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    original_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert original_image.status_code == 200

    files_before = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }
    assert files_before

    original_write_bytes = Path.write_bytes
    failed_paths = []

    def fail_reference_write(self, data):
        if "face-references" in self.parts and self.suffix == ".webp":
            original_write_bytes(self, data[:16])
            failed_paths.append(self)
            raise OSError("Falha simulada durante a gravacao da referencia.")

        return original_write_bytes(self, data)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "write_bytes", fail_reference_write)

        with TestClient(
            client.app,
            raise_server_exceptions=False,
        ) as failure_client:
            rejected = failure_client.post(
                f"{CURATION}/references/{reference_id}/correction",
                json={
                    "remove_media_link": True,
                    "replacement_face": {
                        **box,
                        "person_id": correct["id"],
                    },
                    "teach": True,
                },
                headers=headers,
            )

    assert rejected.status_code == 500, rejected.text

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0] == face.json()

    original_references = client.get(
        f"{CURATION}/people/{wrong['id']}/references",
        headers=headers,
    )
    assert original_references.status_code == 200
    assert original_references.json()["total"] == 1
    assert original_references.json()["items"][0]["id"] == reference_id

    new_references = client.get(
        f"{CURATION}/people/{correct['id']}/references",
        headers=headers,
    )
    assert new_references.status_code == 200
    assert new_references.json()["total"] == 0

    for person, expected in ((wrong, 1), (correct, 0)):
        linked = client.get(
            f"/api/fotos/people/{person['id']}/media",
            headers=headers,
        )
        assert linked.status_code == 200
        assert linked.json()["total"] == expected

    preserved_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert preserved_image.status_code == 200
    assert preserved_image.content == original_image.content

    files_after = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }

    assert files_after == files_before

    assert len(failed_paths) == 1
    assert not failed_paths[0].exists()


def test_conclude_correction_requires_manager_permission(
    client: TestClient,
    test_settings: Settings,
    media_context: tuple,
    monkeypatch,
) -> None:
    org, tenant, environment, _, admin = media_context

    person = create_person(
        client, environment, admin, name="Pessoa protegida"
    )

    media_id = ready_image(client, environment, admin)

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.05,
            "y": 0.05,
            "width": 0.4,
            "height": 0.4,
            "person_id": person["id"],
        },
        headers=admin,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=admin,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    viewer = create_user(
        client,
        org,
        tenant_id=tenant,
        environment_id=environment,
        email="viewer.correction@deja.com",
        role="viewer",
        module_access={"fotos": "viewer"},
    )

    viewer_headers = authorization_headers(
        test_settings, viewer
    )

    denied = client.post(
        f"{CURATION}/references/{reference_id}/correction",
        json={"remove_media_link": True},
        headers=viewer_headers,
    )
    assert denied.status_code == 403, denied.text

    references = client.get(
        f"{CURATION}/people/{person['id']}/references",
        headers=admin,
    )
    assert references.status_code == 200
    assert references.json()["total"] == 1
    assert references.json()["items"][0]["id"] == reference_id

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=admin,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0]["id"] == face.json()["id"]

    linked = client.get(
        f"/api/fotos/people/{person['id']}/media",
        headers=admin,
    )
    assert linked.status_code == 200
    assert linked.json()["total"] == 1

    preview = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=admin,
    )
    assert preview.status_code == 200


def test_conclude_correction_preserves_environment_isolation(
    client: TestClient,
    test_settings: Settings,
    media_context: tuple,
    monkeypatch,
) -> None:
    org, tenant, environment, _, admin = media_context

    other_environment = create_environment(
        client, tenant, name="Ambiente isolado"
    )
    other_environment_id = str(other_environment["id"])

    person = create_person(
        client,
        other_environment_id,
        admin,
        name="Pessoa de outro ambiente",
    )

    media_id = ready_image(
        client, other_environment_id, admin
    )

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.05,
            "y": 0.05,
            "width": 0.4,
            "height": 0.4,
            "person_id": person["id"],
        },
        headers=admin,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=admin,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    manager = create_user(
        client,
        org,
        tenant_id=tenant,
        environment_id=environment,
        email="manager.isolated.correction@deja.com",
        role="viewer",
        module_access={"fotos": "manager"},
    )

    manager_headers = authorization_headers(
        test_settings, manager
    )

    denied = client.post(
        f"{CURATION}/references/{reference_id}/correction",
        json={"remove_media_link": True},
        headers=manager_headers,
    )
    assert denied.status_code == 403, denied.text

    references = client.get(
        f"{CURATION}/people/{person['id']}/references",
        headers=admin,
    )
    assert references.status_code == 200
    assert references.json()["total"] == 1
    assert references.json()["items"][0]["id"] == reference_id

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=admin,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0]["id"] == face.json()["id"]

    linked = client.get(
        f"/api/fotos/people/{person['id']}/media",
        headers=admin,
    )
    assert linked.status_code == 200
    assert linked.json()["total"] == 1

    preview = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=admin,
    )
    assert preview.status_code == 200


def test_reference_correction_rejects_person_from_another_environment(
    client: TestClient,
    media_context: tuple,
    test_settings: Settings,
    monkeypatch,
) -> None:
    _, tenant, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers, name="Pessoa original"
    )
    other_environment = create_environment(
        client, tenant, name="Ambiente da pessoa substituta"
    )

    correct = create_person(
        client,
        str(other_environment["id"]),
        headers,
        name="Pessoa de outro ambiente",
    )

    media_id = ready_image(client, environment, headers)

    box = {
        "x": 0.05,
        "y": 0.05,
        "width": 0.4,
        "height": 0.4,
    }

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={**box, "person_id": wrong["id"]},
        headers=headers,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=headers,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    original_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert original_image.status_code == 200

    files_before = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }
    assert files_before

    rejected = client.post(
        f"{CURATION}/references/{reference_id}/correction",
        json={
            "remove_media_link": True,
            "replacement_face": {
                **box,
                "person_id": correct["id"],
            },
            "teach": True,
        },
        headers=headers,
    )

    assert rejected.status_code == 409, rejected.text
    assert rejected.json()["error"] == "fotos_face_invalid"

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0] == face.json()

    original_references = client.get(
        f"{CURATION}/people/{wrong['id']}/references",
        headers=headers,
    )
    assert original_references.status_code == 200
    assert original_references.json()["total"] == 1
    assert original_references.json()["items"][0]["id"] == reference_id

    new_references = client.get(
        f"{CURATION}/people/{correct['id']}/references",
        headers=headers,
    )
    assert new_references.status_code == 200
    assert new_references.json()["total"] == 0

    for person, expected in ((wrong, 1), (correct, 0)):
        linked = client.get(
            f"/api/fotos/people/{person['id']}/media",
            headers=headers,
        )
        assert linked.status_code == 200
        assert linked.json()["total"] == expected

    preserved_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert preserved_image.status_code == 200
    assert preserved_image.content == original_image.content

    files_after = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }

    assert files_after == files_before


@pytest.mark.parametrize(
    "remove_link,replacement,expected_wrong,expected_correct",
    [
        (False, "none", 1, 0),
        (True, "none", 0, 0),
        (True, "other", 0, 1),
        (True, "same", 1, 0),
    ],
)
def test_reference_correction_without_teaching(
    client: TestClient,
    media_context: tuple,
    test_settings: Settings,
    monkeypatch,
    remove_link,
    replacement,
    expected_wrong,
    expected_correct,
) -> None:
    organization, tenant, environment, _, headers = media_context

    reference_dir = (
        test_settings.uploads_dir
        / "fotos"
        / organization
        / tenant
        / environment
        / "face-references"
    )

    wrong = create_person(
        client, environment, headers, name="Pessoa original"
    )
    correct = create_person(
        client, environment, headers, name="Pessoa substituta"
    )

    media_id = ready_image(client, environment, headers)

    box = {
        "x": 0.05,
        "y": 0.05,
        "width": 0.4,
        "height": 0.4,
    }

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={**box, "person_id": wrong["id"]},
        headers=headers,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=headers,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    files_before = {
        file
        for file in reference_dir.rglob("*.webp")
    }

    assert len(files_before) == 1

    payload = {
        "remove_media_link": remove_link,
        "teach": False,
    }

    chosen = None

    if replacement != "none":
        chosen = wrong if replacement == "same" else correct

        payload["replacement_face"] = {
            **box,
            "person_id": chosen["id"],
        }

    def unexpected_teaching(*args, **kwargs):
        raise AssertionError("Ensino a IA nao solicitado.")

    monkeypatch.setattr(
        engine,
        "validate_reference",
        unexpected_teaching,
    )

    response = client.post(
        f"{CURATION}/references/{reference_id}/correction",
        json=payload,
        headers=headers,
    )

    assert response.status_code == 204, response.text

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == (0 if chosen is None else 1)

    if chosen is not None:
        new_face = faces.json()["items"][0]

        assert new_face["id"] != face.json()["id"]
        assert new_face["person_id"] == chosen["id"]
        assert new_face["status"] == "confirmed"
        assert new_face["origin"] == "manual"

    for person, expected in (
        (wrong, expected_wrong),
        (correct, expected_correct),
    ):
        linked = client.get(
            f"/api/fotos/people/{person['id']}/media",
            headers=headers,
        )
        assert linked.status_code == 200
        assert linked.json()["total"] == expected

        references = client.get(
            f"{CURATION}/people/{person['id']}/references",
            headers=headers,
        )
        assert references.status_code == 200
        assert references.json()["total"] == 0

    assert client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    ).status_code == 404

    assert all(not file.exists() for file in files_before)

    files_after = {
        file
        for file in reference_dir.rglob("*.webp")
    }

    assert not files_after

    assert client.get(
        f"/api/fotos/media/{media_id}/preview",
        headers=headers,
    ).status_code == 200

def test_integral_photograph_correction(
    client: TestClient,
    media_context: tuple,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers, name="Pessoa incorreta"
    )
    correct = create_person(
        client, environment, headers, name="Pessoa identificada"
    )
    other = create_person(
        client, environment, headers, name="Pessoa preservada"
    )
    new_a = create_person(
        client, environment, headers, name="Nova pessoa A"
    )
    new_b = create_person(
        client, environment, headers, name="Nova pessoa B"
    )

    media_id = ready_image(client, environment, headers)

    box = {
        "x": 0.05,
        "y": 0.05,
        "width": 0.4,
        "height": 0.4,
    }

    def create_face(person_id=None, **coordinates):
        response = client.post(
            f"{CURATION}/media/{media_id}/faces",
            json={
                **box,
                **coordinates,
                "person_id": person_id,
            },
            headers=headers,
        )
        assert response.status_code == 201, response.text
        return response.json()

    wrong_face = create_face(wrong["id"])
    unknown_face = create_face(x=0.55)
    preserved_face = create_face(other["id"], y=0.55)

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    def teach(face):
        response = client.post(
            f"{CURATION}/faces/{face['id']}/teach",
            headers=headers,
        )
        assert response.status_code == 200, response.text
        return response.json()

    original_reference = teach(wrong_face)
    preserved_reference = teach(preserved_face)

    photo_before = client.get(
        f"/api/fotos/media/{media_id}/preview",
        headers=headers,
    )
    assert photo_before.status_code == 200

    endpoint = (
        f"{CURATION}/references/"
        f"{original_reference['id']}/photograph-correction"
    )

    payload = {
        "remove_media_link": True,
        "removed_face_ids": [wrong_face["id"]],
        "identifications": [
            {
                "face_id": unknown_face["id"],
                "person_id": correct["id"],
            },
        ],
        "new_faces": [
            {
                **box,
                "person_id": new_a["id"],
                "teach": True,
            },
            {
                **box,
                "x": 0.55,
                "y": 0.55,
                "person_id": new_b["id"],
                "teach": True,
            },
        ],
        "teach_face_ids": [unknown_face["id"]],
    }

    response = client.post(
        endpoint,
        json=payload,
        headers=headers,
    )

    assert response.status_code == 204, response.text

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )

    assert faces.status_code == 200, faces.text
    assert faces.json()["total"] == 4

    by_person = {
        face["person_id"]: face
        for face in faces.json()["items"]
    }

    assert wrong["id"] not in by_person
    assert by_person[correct["id"]]["id"] == unknown_face["id"]
    assert by_person[other["id"]]["id"] == preserved_face["id"]

    for person in (correct, other, new_a, new_b):
        assert by_person[person["id"]]["status"] == "confirmed"

    for person, expected in (
        (wrong, 0),
        (correct, 1),
        (other, 1),
        (new_a, 1),
        (new_b, 1),
    ):
        references = client.get(
            f"{CURATION}/people/{person['id']}/references",
            headers=headers,
        )

        assert references.status_code == 200
        assert references.json()["total"] == expected

        linked = client.get(
            f"/api/fotos/people/{person['id']}/media",
            headers=headers,
        )

        assert linked.status_code == 200
        assert linked.json()["total"] == expected

        if expected:
            reference = references.json()["items"][0]

            assert reference["face_id"] == by_person[person["id"]]["id"]

            image = client.get(
                f"{CURATION}/references/{reference['id']}/image",
                headers=headers,
            )

            assert image.status_code == 200

    assert client.get(
        f"{CURATION}/references/{original_reference['id']}/image",
        headers=headers,
    ).status_code == 404

    assert client.get(
        f"{CURATION}/references/{preserved_reference['id']}/image",
        headers=headers,
    ).status_code == 200

    photo_after = client.get(
        f"/api/fotos/media/{media_id}/preview",
        headers=headers,
    )

    assert photo_after.status_code == 200
    assert photo_after.content == photo_before.content


def test_photograph_correction_rolls_back_multiple_faces(
    client: TestClient,
    media_context: tuple,
    test_settings: Settings,
    monkeypatch,
) -> None:
    _, _, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers, name="Pessoa original"
    )
    correct = create_person(
        client, environment, headers, name="Pessoa substituta"
    )

    media_id = ready_image(client, environment, headers)

    box = {
        "x": 0.05,
        "y": 0.05,
        "width": 0.4,
        "height": 0.4,
    }

    face = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={**box, "person_id": wrong["id"]},
        headers=headers,
    )
    assert face.status_code == 201, face.text

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face.json()['id']}/teach",
        headers=headers,
    )
    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    original_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert original_image.status_code == 200

    files_before = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }
    assert files_before

    from sqlalchemy.orm import Session

    def fail_commit(self):
        raise RuntimeError("Falha simulada durante o commit.")

    with monkeypatch.context() as patch:
        patch.setattr(Session, "commit", fail_commit)

        with TestClient(
            client.app,
            raise_server_exceptions=False,
        ) as failure_client:
            rejected = failure_client.post(
                f"{CURATION}/references/{reference_id}/photograph-correction",
                json={
                    "remove_media_link": True,
                    "removed_face_ids": [face.json()["id"]],
                    "identifications": [],
                    "new_faces": [
                        {
                            **box,
                            "person_id": correct["id"],
                            "teach": True,
                        },
                        {
                            **box,
                            "x": 0.55,
                            "person_id": correct["id"],
                            "teach": True,
                        },
                    ],
                    "teach_face_ids": [],
                },
                headers=headers,
            )

    assert rejected.status_code == 500, rejected.text

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )
    assert faces.status_code == 200
    assert faces.json()["total"] == 1
    assert faces.json()["items"][0] == face.json()

    original_references = client.get(
        f"{CURATION}/people/{wrong['id']}/references",
        headers=headers,
    )
    assert original_references.status_code == 200
    assert original_references.json()["total"] == 1
    assert original_references.json()["items"][0]["id"] == reference_id

    new_references = client.get(
        f"{CURATION}/people/{correct['id']}/references",
        headers=headers,
    )
    assert new_references.status_code == 200
    assert new_references.json()["total"] == 0

    for person, expected in ((wrong, 1), (correct, 0)):
        linked = client.get(
            f"/api/fotos/people/{person['id']}/media",
            headers=headers,
        )
        assert linked.status_code == 200
        assert linked.json()["total"] == expected

    preserved_image = client.get(
        f"{CURATION}/references/{reference_id}/image",
        headers=headers,
    )
    assert preserved_image.status_code == 200
    assert preserved_image.content == original_image.content

    files_after = {
        file.relative_to(test_settings.uploads_dir): file.read_bytes()
        for file in test_settings.uploads_dir.rglob("*.webp")
        if "face-references" in file.parts
    }

    assert files_after == files_before
