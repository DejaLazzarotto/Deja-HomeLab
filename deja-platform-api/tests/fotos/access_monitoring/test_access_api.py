"""Testes de integracao do monitoramento de acessos ao Vivaro."""

import pytest

from tests.authentication.test_authentication_api import (
    create_environment,
    create_organization,
    create_tenant,
    create_user,
)
from tests.authentication.test_user_authorization_api import (
    authorization_headers,
)


ACCESS_URL = "/api/fotos/accesses"


@pytest.fixture()
def access_context(client, test_settings):
    organization = create_organization(
        client,
        name="Familia de Testes",
        enabled_modules={"fotos"},
    )

    tenant = create_tenant(
        client,
        str(organization["id"]),
    )

    environment = create_environment(
        client,
        str(tenant["id"]),
    )

    viewer = create_user(
        client,
        str(organization["id"]),
        tenant_id=str(tenant["id"]),
        environment_id=str(environment["id"]),
        email="viewer.access@deja.com",
        role="viewer",
        module_access={"fotos": "viewer"},
    )

    manager = create_user(
        client,
        str(organization["id"]),
        tenant_id=str(tenant["id"]),
        environment_id=str(environment["id"]),
        email="manager.access@deja.com",
        role="manager",
        module_access={"fotos": "manager"},
    )

    administrator = create_user(
        client,
        None,
        email="admin.access@deja.com",
        role="platform_admin",
    )

    return {
        "organization": organization,
        "tenant": tenant,
        "environment": environment,
        "viewer": viewer,
        "manager": manager,
        "viewer_headers": authorization_headers(
            test_settings, viewer
        ),
        "manager_headers": authorization_headers(
            test_settings, manager
        ),
        "admin_headers": authorization_headers(
            test_settings, administrator
        ),
    }


def test_requires_authentication(client):
    response = client.post(
        f"{ACCESS_URL}/events",
        json={"event_type": "app_open"},
    )

    assert response.status_code == 401

    for endpoint in ("events", "summary"):
        response = client.get(
            f"{ACCESS_URL}/{endpoint}"
        )

        assert response.status_code == 401


def test_viewer_records_activity(client, access_context):
    response = client.post(
        f"{ACCESS_URL}/events",
        headers=access_context["viewer_headers"],
        json={"event_type": "app_open"},
    )

    assert response.status_code == 204, response.text


@pytest.mark.parametrize("endpoint", ["events", "summary"])
def test_viewer_cannot_read_monitoring(
    client, access_context, endpoint
):
    response = client.get(
        f"{ACCESS_URL}/{endpoint}",
        headers=access_context["viewer_headers"],
    )

    assert response.status_code == 403, response.text


def test_manager_reads_recorded_activity(
    client, access_context
):
    recorded = client.post(
        f"{ACCESS_URL}/events",
        headers=access_context["viewer_headers"],
        json={"event_type": "app_open"},
    )

    assert recorded.status_code == 204, recorded.text

    response = client.get(
        f"{ACCESS_URL}/events",
        headers=access_context["manager_headers"],
    )

    assert response.status_code == 200, response.text

    data = response.json()

    assert data["total"] == 1
    assert len(data["items"]) == 1

    event = data["items"][0]

    assert event["event_type"] == "app_open"
    assert event["user_id"] == access_context["viewer"]["id"]


def test_platform_admin_selects_environment(
    client, access_context
):
    response = client.get(
        f"{ACCESS_URL}/summary",
        headers=access_context["admin_headers"],
        params={
            "environment_id": access_context["environment"]["id"]
        },
    )

    assert response.status_code == 200, response.text
    assert response.json()["total_events"] == 0


def test_daily_summary_with_recorded_activity(
    client, access_context
):
    for event_type in ("app_open", "login", "dates_view"):
        recorded = client.post(
            f"{ACCESS_URL}/events",
            headers=access_context["viewer_headers"],
            json={"event_type": event_type},
        )

        assert recorded.status_code == 204, recorded.text

    response = client.get(
        f"{ACCESS_URL}/summary",
        headers=access_context["manager_headers"],
    )

    assert response.status_code == 200, response.text

    data = response.json()

    assert data["total_users"] == 1
    assert data["total_events"] == 3
    assert data["app_opens"] == 1
    assert data["logins"] == 1

    daily = data["daily_activity"]

    assert len(daily) >= 30
    assert sum(item["total_events"] for item in daily) == 3
    assert sum(item["app_opens"] for item in daily) == 1
    assert any(item["total_events"] == 0 for item in daily)


@pytest.mark.parametrize("endpoint", ["events", "summary"])
def test_cross_family_access_isolation(
    client, access_context, test_settings, endpoint
):
    other_organization = create_organization(
        client,
        name="Outra Familia",
        enabled_modules={"fotos"},
    )

    other_tenant = create_tenant(
        client,
        str(other_organization["id"]),
    )

    other_environment = create_environment(
        client,
        str(other_tenant["id"]),
    )

    other_viewer = create_user(
        client,
        str(other_organization["id"]),
        tenant_id=str(other_tenant["id"]),
        environment_id=str(other_environment["id"]),
        email="other.family@deja.com",
        role="viewer",
        module_access={"fotos": "viewer"},
    )

    other_headers = authorization_headers(
        test_settings,
        other_viewer,
    )

    for _ in range(3):
        recorded = client.post(
            f"{ACCESS_URL}/events",
            headers=other_headers,
            json={"event_type": "app_open"},
        )

        assert recorded.status_code == 204, recorded.text

    recorded = client.post(
        f"{ACCESS_URL}/events",
        headers=access_context["viewer_headers"],
        json={"event_type": "app_open"},
    )

    assert recorded.status_code == 204, recorded.text

    own_response = client.get(
        f"{ACCESS_URL}/{endpoint}",
        headers=access_context["manager_headers"],
    )

    assert own_response.status_code == 200, own_response.text

    own_data = own_response.json()

    if endpoint == "events":
        assert own_data["total"] == 1
        assert own_data["items"][0]["user_id"] == (
            access_context["viewer"]["id"]
        )
    else:
        assert own_data["total_events"] == 1
        assert own_data["total_users"] == 1

    denied = client.get(
        f"{ACCESS_URL}/{endpoint}",
        headers=access_context["manager_headers"],
        params={
            "environment_id": other_environment["id"],
        },
    )

    assert denied.status_code == 403, denied.text

    allowed = client.get(
        f"{ACCESS_URL}/{endpoint}",
        headers=access_context["admin_headers"],
        params={
            "environment_id": other_environment["id"],
        },
    )

    assert allowed.status_code == 200, allowed.text

    other_data = allowed.json()

    if endpoint == "events":
        assert other_data["total"] == 3
    else:
        assert other_data["total_events"] == 3
        assert other_data["total_users"] == 1


def test_access_history_pagination(client, access_context):
    for event_type in (
        "app_open",
        "login",
        "dates_view",
        "app_open",
        "logout",
    ):
        recorded = client.post(
            f"{ACCESS_URL}/events",
            headers=access_context["viewer_headers"],
            json={"event_type": event_type},
        )

        assert recorded.status_code == 204, recorded.text

    event_ids = []

    for page, expected_size in ((1, 2), (2, 2), (3, 1), (4, 0)):
        response = client.get(
            f"{ACCESS_URL}/events",
            headers=access_context["manager_headers"],
            params={"page": page, "page_size": 2},
        )

        assert response.status_code == 200, response.text

        data = response.json()

        assert data["total"] == 5
        assert data["total_pages"] == 3
        assert data["page"] == page
        assert len(data["items"]) == expected_size

        event_ids.extend(
            item["id"] for item in data["items"]
        )

    assert len(event_ids) == 5
    assert len(set(event_ids)) == 5


def test_access_history_event_filter(client, access_context):
    for event_type in ("app_open", "login", "app_open"):
        recorded = client.post(
            f"{ACCESS_URL}/events",
            headers=access_context["viewer_headers"],
            json={"event_type": event_type},
        )

        assert recorded.status_code == 204, recorded.text

    response = client.get(
        f"{ACCESS_URL}/events",
        headers=access_context["manager_headers"],
        params={"event_type": "app_open"},
    )

    assert response.status_code == 200, response.text

    data = response.json()

    assert data["total"] == 2
    assert all(
        item["event_type"] == "app_open"
        for item in data["items"]
    )


def test_access_history_user_filter(client, access_context):
    for role in ("viewer", "manager"):
        recorded = client.post(
            f"{ACCESS_URL}/events",
            headers=access_context[f"{role}_headers"],
            json={"event_type": "app_open"},
        )

        assert recorded.status_code == 204, recorded.text

    response = client.get(
        f"{ACCESS_URL}/events",
        headers=access_context["manager_headers"],
        params={"user_id": access_context["viewer"]["id"]},
    )

    assert response.status_code == 200, response.text

    data = response.json()

    assert data["total"] == 1
    assert data["items"][0]["user_id"] == (
        access_context["viewer"]["id"]
    )


def test_access_retention(
    client, access_context, test_session_factory
):
    from datetime import datetime, timedelta, timezone
    from sqlalchemy import select
    from deja_platform_api.fotos.access_monitoring.models import (
        FotosAccessEventModel,
    )
    from deja_platform_api.fotos.access_monitoring.repository import (
        FotosAccessEventRepository,
    )

    now = datetime.now(timezone.utc).replace(tzinfo=None)

    with test_session_factory() as session:
        for age in (1, 29, 31, 60):
            session.add(
                FotosAccessEventModel(
                    organization_id=access_context["organization"]["id"],
                    tenant_id=access_context["tenant"]["id"],
                    environment_id=access_context["environment"]["id"],
                    user_id=access_context["viewer"]["id"],
                    event_type="app_open",
                    created_at=now - timedelta(days=age),
                )
            )

        session.commit()

    history = client.get(
        f"{ACCESS_URL}/events",
        headers=access_context["manager_headers"],
    )

    assert history.status_code == 200, history.text
    assert history.json()["total"] == 2

    summary = client.get(
        f"{ACCESS_URL}/summary",
        headers=access_context["manager_headers"],
    )

    assert summary.status_code == 200, summary.text
    assert summary.json()["total_events"] == 2
    assert summary.json()["app_opens"] == 2

    with test_session_factory() as session:
        repository = FotosAccessEventRepository(session)

        deleted = repository.delete_expired_events()

        assert deleted == 2

        remaining = session.execute(
            select(FotosAccessEventModel)
        ).scalars().all()

        assert len(remaining) == 2

        remaining_ages = sorted(
            (now - item.created_at).days
            for item in remaining
        )

        assert remaining_ages == [1, 29]

        assert repository.delete_expired_events() == 0


@pytest.mark.parametrize(
    "event_type",
    [
        "photo_view",
        "video_play",
        "album_view",
        "person_view",
        "favorite_add",
        "favorite_remove",
    ],
)
def test_access_rejects_missing_resource(
    client, access_context, event_type
):
    from uuid import uuid4

    response = client.post(
        f"{ACCESS_URL}/events",
        headers=access_context["viewer_headers"],
        json={
            "event_type": event_type,
            "resource_id": str(uuid4()),
        },
    )

    assert response.status_code == 404, response.text

    history = client.get(
        f"{ACCESS_URL}/events",
        headers=access_context["manager_headers"],
    )

    assert history.status_code == 200, history.text
    assert history.json()["total"] == 0


@pytest.mark.parametrize("event_type", ["album_view", "person_view"])
def test_access_records_existing_resource(
    client, access_context, event_type
):
    from tests.fotos.albums.test_albums_api import (
        FIRST_ALBUM,
        create_album,
    )
    from tests.fotos.people.test_people_api import (
        create_person,
    )

    environment_id = str(
        access_context["environment"]["id"]
    )

    headers = access_context["admin_headers"]

    if event_type == "album_view":
        resource = create_album(
            client,
            FIRST_ALBUM,
            environment_id,
            headers,
        )
    else:
        resource = create_person(
            client,
            environment_id,
            headers,
            name="Pessoa de Teste",
        )

    response = client.post(
        f"{ACCESS_URL}/events",
        headers=access_context["viewer_headers"],
        json={
            "event_type": event_type,
            "resource_id": resource["id"],
        },
    )

    assert response.status_code == 204, response.text

    history = client.get(
        f"{ACCESS_URL}/events",
        headers=access_context["manager_headers"],
    )

    assert history.status_code == 200, history.text

    data = history.json()

    assert data["total"] == 1

    event = data["items"][0]

    assert event["event_type"] == event_type
    assert event["resource_id"] == resource["id"]
    assert event["resource_name"] == resource["name"]
    assert event["user_id"] == access_context["viewer"]["id"]

    summary = client.get(
        f"{ACCESS_URL}/summary",
        headers=access_context["manager_headers"],
    )

    assert summary.status_code == 200, summary.text

    counter = (
        "albums_viewed"
        if event_type == "album_view"
        else "people_viewed"
    )

    assert summary.json()[counter] == 1


@pytest.mark.parametrize(
    "event_type",
    [
        "photo_view",
        "video_play",
        "favorite_add",
        "favorite_remove",
    ],
)
def test_access_records_media_resource(
    client, access_context, event_type
):
    from tests.fotos.curation.test_curation_api import (
        ready_image,
        ready_video,
    )

    environment_id = str(
        access_context["environment"]["id"]
    )

    headers = access_context["admin_headers"]

    if event_type == "video_play":
        media_id = ready_video(
            client,
            environment_id,
            headers,
        )
    else:
        media_id = ready_image(
            client,
            environment_id,
            headers,
        )

    response = client.post(
        f"{ACCESS_URL}/events",
        headers=access_context["viewer_headers"],
        json={
            "event_type": event_type,
            "resource_id": media_id,
        },
    )

    assert response.status_code == 204, response.text

    history = client.get(
        f"{ACCESS_URL}/events",
        headers=access_context["manager_headers"],
    )

    assert history.status_code == 200, history.text

    data = history.json()

    assert data["total"] == 1

    event = data["items"][0]

    assert event["event_type"] == event_type
    assert event["resource_id"] == media_id
    assert event["resource_name"]
    assert event["user_id"] == access_context["viewer"]["id"]

    summary = client.get(
        f"{ACCESS_URL}/summary",
        headers=access_context["manager_headers"],
    )

    assert summary.status_code == 200, summary.text

    totals = summary.json()

    assert totals["total_events"] == 1
    assert totals["photos_viewed"] == (
        1 if event_type == "photo_view" else 0
    )
    assert totals["videos_played"] == (
        1 if event_type == "video_play" else 0
    )


@pytest.mark.parametrize(
    "event_type",
    [
        "photo_view",
        "video_play",
        "album_view",
        "person_view",
        "favorite_add",
        "favorite_remove",
    ],
)
def test_access_rejects_cross_environment_resource(
    client, access_context, event_type
):
    from tests.fotos.albums.test_albums_api import (
        FIRST_ALBUM,
        create_album,
    )
    from tests.fotos.people.test_people_api import (
        create_person,
    )
    from tests.fotos.curation.test_curation_api import (
        ready_image,
        ready_video,
    )

    other_environment = create_environment(
        client,
        str(access_context["tenant"]["id"]),
        name="Outro Ambiente",
    )

    environment_id = str(other_environment["id"])
    headers = access_context["admin_headers"]

    if event_type == "album_view":
        resource = create_album(
            client,
            FIRST_ALBUM,
            environment_id,
            headers,
        )
        resource_id = resource["id"]

    elif event_type == "person_view":
        resource = create_person(
            client,
            environment_id,
            headers,
            name="Pessoa de Outro Ambiente",
        )
        resource_id = resource["id"]

    elif event_type == "video_play":
        resource_id = ready_video(
            client,
            environment_id,
            headers,
        )

    else:
        resource_id = ready_image(
            client,
            environment_id,
            headers,
        )

    response = client.post(
        f"{ACCESS_URL}/events",
        headers=access_context["viewer_headers"],
        json={
            "event_type": event_type,
            "resource_id": resource_id,
        },
    )

    assert response.status_code in (403, 404), response.text

    own_history = client.get(
        f"{ACCESS_URL}/events",
        headers=access_context["manager_headers"],
    )

    assert own_history.status_code == 200, own_history.text
    assert own_history.json()["total"] == 0

    other_history = client.get(
        f"{ACCESS_URL}/events",
        headers=access_context["admin_headers"],
        params={"environment_id": environment_id},
    )

    assert other_history.status_code == 200, other_history.text
    assert other_history.json()["total"] == 0
