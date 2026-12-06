"""Contratos de correcao facial pela tela Avatares."""

import pytest
from fastapi.testclient import TestClient

from tests.fotos.curation.test_curation_api import ready_image
from tests.fotos.people.test_people_api import create_person


CURATION = "/api/fotos/curation"
PEOPLE = "/api/fotos/people"


@pytest.mark.parametrize("keep_original_face", [False, True])
def test_avatar_face_correction_without_reference(
    client: TestClient,
    media_context: tuple,
    keep_original_face: bool,
) -> None:
    _, _, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers,
        name="Pessoa incorreta",
    )

    correct = create_person(
        client, environment, headers,
        name="Pessoa correta",
    )

    other = create_person(
        client, environment, headers,
        name="Pessoa preservada",
    )

    media_id = ready_image(client, environment, headers)

    def create_face(person_id, x, y):
        response = client.post(
            f"{CURATION}/media/{media_id}/faces",
            json={
                "x": x,
                "y": y,
                "width": 0.35,
                "height": 0.35,
                "person_id": person_id,
            },
            headers=headers,
        )
        assert response.status_code == 201, response.text
        return response.json()

    wrong_face = create_face(wrong["id"], 0.05, 0.05)
    other_face = create_face(other["id"], 0.55, 0.05)

    original_face = None

    if keep_original_face:
        original_face = create_face(
            wrong["id"], 0.05, 0.55
        )

    def get_total(url):
        response = client.get(url, headers=headers)
        assert response.status_code == 200, response.text
        return response.json()["total"]

    assert get_total(
        f"{CURATION}/people/{wrong['id']}/references"
    ) == 0

    photo_before = client.get(
        f"/api/fotos/media/{media_id}/preview",
        headers=headers,
    )
    assert photo_before.status_code == 200

    endpoint = (
        f"{CURATION}/people/{wrong['id']}"
        f"/faces/{wrong_face['id']}/photograph-correction"
    )

    payload = {
        "remove_media_link": True,
        "identifications": [
            {
                "face_id": wrong_face["id"],
                "person_id": correct["id"],
            }
        ],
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

    by_id = {
        face["id"]: face
        for face in faces.json()["items"]
    }

    assert len(by_id) == (3 if keep_original_face else 2)

    corrected = by_id[wrong_face["id"]]

    assert corrected["person_id"] == correct["id"]
    assert corrected["status"] == "confirmed"

    for field in ("x", "y", "width", "height"):
        assert corrected[field] == wrong_face[field]

    assert by_id[other_face["id"]] == other_face

    if original_face:
        assert by_id[original_face["id"]] == original_face

    expected = 1 if keep_original_face else 0

    assert get_total(
        f"{PEOPLE}/{wrong['id']}/avatar/faces"
    ) == expected

    assert get_total(
        f"{PEOPLE}/{wrong['id']}/media"
    ) == expected

    assert get_total(
        f"{PEOPLE}/{correct['id']}/avatar/faces"
    ) == 1

    assert get_total(
        f"{PEOPLE}/{correct['id']}/media"
    ) == 1

    assert get_total(
        f"{PEOPLE}/{other['id']}/media"
    ) == 1

    for person in (wrong, correct, other):
        assert get_total(
            f"{CURATION}/people/{person['id']}/references"
        ) == 0

    photo_after = client.get(
        f"/api/fotos/media/{media_id}/preview",
        headers=headers,
    )

    assert photo_after.status_code == 200
    assert photo_after.content == photo_before.content

    repeated = client.post(
        endpoint,
        json=payload,
        headers=headers,
    )

    assert repeated.status_code == 409, repeated.text


@pytest.mark.parametrize(
    "scenario",
    ["viewer", "other_environment", "wrong_reference"],
)
def test_avatar_face_correction_security(
    client: TestClient,
    media_context: tuple,
    test_settings,
    monkeypatch,
    scenario: str,
) -> None:
    from deja_platform_api.fotos.curation import engine
    from tests.authentication.test_authentication_api import (
        create_environment,
        create_user,
    )
    from tests.authentication.test_user_authorization_api import (
        authorization_headers,
    )

    org, tenant, environment, _, headers = media_context

    wrong = create_person(
        client, environment, headers,
        name="Pessoa original",
    )

    target_environment = environment

    if scenario == "other_environment":
        created_environment = create_environment(
            client,
            tenant,
            name="Outro ambiente",
        )
        target_environment = str(created_environment["id"])

    correct = create_person(
        client, target_environment, headers,
        name="Pessoa substituta",
    )

    media_id = ready_image(client, environment, headers)

    created = client.post(
        f"{CURATION}/media/{media_id}/faces",
        json={
            "x": 0.05,
            "y": 0.05,
            "width": 0.4,
            "height": 0.4,
            "person_id": wrong["id"],
        },
        headers=headers,
    )

    assert created.status_code == 201, created.text

    face = created.json()

    monkeypatch.setattr(
        engine,
        "validate_reference",
        lambda crop, models_dir: True,
    )

    reference = client.post(
        f"{CURATION}/faces/{face['id']}/teach",
        headers=headers,
    )

    assert reference.status_code == 200, reference.text

    reference_id = reference.json()["id"]

    reference_url = (
        f"{CURATION}/references/{reference_id}/image"
    )

    original_image = client.get(
        reference_url,
        headers=headers,
    )

    assert original_image.status_code == 200

    endpoint = (
        f"{CURATION}/people/{wrong['id']}"
        f"/faces/{face['id']}/photograph-correction"
    )

    request_headers = headers

    if scenario == "viewer":
        viewer = create_user(
            client,
            org,
            tenant_id=tenant,
            environment_id=environment,
            email="viewer.avatar.correction@deja.com",
            role="viewer",
            module_access={"fotos": "viewer"},
        )

        request_headers = authorization_headers(
            test_settings,
            viewer,
        )

    response = client.post(
        endpoint,
        json={
            "remove_media_link": True,
            "identifications": [
                {
                    "face_id": face["id"],
                    "person_id": correct["id"],
                }
            ],
        },
        headers=request_headers,
    )

    expected_status = {
        "viewer": 403,
        "other_environment": 409,
        "wrong_reference": 204,
    }[scenario]

    assert response.status_code == expected_status, response.text

    success = scenario == "wrong_reference"

    faces = client.get(
        f"{CURATION}/media/{media_id}/faces",
        headers=headers,
    )

    assert faces.status_code == 200
    assert faces.json()["total"] == 1

    updated_face = faces.json()["items"][0]

    assert updated_face["id"] == face["id"]

    if success:
        assert updated_face["person_id"] == correct["id"]
        assert updated_face["status"] == "confirmed"
    else:
        assert updated_face == face

    for person, expected_links, expected_references in (
        (wrong, 0 if success else 1, 0 if success else 1),
        (correct, 1 if success else 0, 0),
    ):
        linked = client.get(
            f"{PEOPLE}/{person['id']}/media",
            headers=headers,
        )

        assert linked.status_code == 200, linked.text
        assert linked.json()["total"] == expected_links

        references = client.get(
            f"{CURATION}/people/{person['id']}/references",
            headers=headers,
        )

        assert references.status_code == 200
        assert references.json()["total"] == expected_references

    reference_after = client.get(
        reference_url,
        headers=headers,
    )

    if success:
        assert reference_after.status_code == 404
    else:
        assert reference_after.status_code == 200
        assert reference_after.content == original_image.content
