"""Testes dos contratos de eventos de acesso ao Vivaro."""

from uuid import uuid4

import pytest
from pydantic import ValidationError

from deja_platform_api.fotos.access_monitoring.schemas import (
    AccessEventCreate,
    AccessEventType,
)


@pytest.mark.parametrize(
    "event_type",
    [
        "app_open",
        "login",
        "logout",
        "dates_view",
    ],
)
def test_accepts_events_without_resource(event_type):
    event = AccessEventCreate(event_type=event_type)

    assert event.event_type == AccessEventType(event_type)
    assert event.resource_id is None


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
def test_accepts_events_with_resource(event_type):
    resource_id = uuid4()

    event = AccessEventCreate(
        event_type=event_type,
        resource_id=resource_id,
    )

    assert event.event_type == AccessEventType(event_type)
    assert event.resource_id == resource_id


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
def test_rejects_missing_resource(event_type):
    with pytest.raises(ValidationError):
        AccessEventCreate(event_type=event_type)


@pytest.mark.parametrize(
    "event_type",
    [
        "app_open",
        "login",
        "logout",
        "dates_view",
    ],
)
def test_rejects_unexpected_resource(event_type):
    with pytest.raises(ValidationError):
        AccessEventCreate(
            event_type=event_type,
            resource_id=uuid4(),
        )


def test_rejects_unknown_event_type():
    with pytest.raises(ValidationError):
        AccessEventCreate(event_type="unknown_event")


def test_rejects_invalid_resource_id():
    with pytest.raises(ValidationError):
        AccessEventCreate(
            event_type="photo_view",
            resource_id="invalid-id",
        )


@pytest.mark.parametrize(
    "field",
    [
        "user_id",
        "user_name",
        "organization_id",
        "tenant_id",
        "environment_id",
        "resource_name",
        "device_type",
        "created_at",
        "password",
        "ip_address",
    ],
)
def test_rejects_client_controlled_metadata(field):
    payload = {
        "event_type": "app_open",
        field: "untrusted-value",
    }

    with pytest.raises(ValidationError):
        AccessEventCreate(**payload)
