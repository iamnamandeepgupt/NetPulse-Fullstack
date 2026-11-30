import pytest

from app.repositories.device_repository import (
    DeviceAlreadyExistsError,
    DeviceNotFoundError,
    InMemoryDeviceRepository,
)
from app.services.device_service import DeviceService


@pytest.fixture
def service():
    return DeviceService(InMemoryDeviceRepository())


def device(status="online"):
    return {
        "device_id": "RTR-101",
        "name": "Branch Router",
        "device_type": "router",
        "ip_address": "192.168.10.1",
        "status": status,
    }


def test_register(service):
    assert service.register(device())["device_id"] == "RTR-101"


def test_duplicate_id(service):
    service.register(device())
    with pytest.raises(DeviceAlreadyExistsError):
        service.register(device())


def test_missing_device(service):
    with pytest.raises(DeviceNotFoundError):
        service.get("missing")
    with pytest.raises(DeviceNotFoundError):
        service.update_status("missing", "offline")


def test_initial_offline_creates_no_alert(service):
    service.register(device("offline"))
    assert service.repository.list_alerts() == []


def test_online_to_offline_creates_one_alert(service):
    service.register(device())
    service.update_status("RTR-101", "offline")
    assert len(service.repository.list_alerts()) == 1


def test_repeated_offline_keeps_one_alert(service):
    service.register(device())
    service.update_status("RTR-101", "offline")
    service.update_status("RTR-101", "offline")
    assert len(service.repository.list_alerts()) == 1
