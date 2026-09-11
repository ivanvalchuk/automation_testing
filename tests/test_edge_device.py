import os

import pytest
import requests


BASE_URLS = [
    os.getenv("EDGE_DEVICE_01_URL", "http://localhost:8001"),
    os.getenv("EDGE_DEVICE_02_URL", "http://localhost:8002"),
]


@pytest.mark.parametrize("base_url", BASE_URLS)
def test_device_is_healthy(base_url):
    response = requests.get(f"{base_url}/health", timeout=5)

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize("base_url", BASE_URLS)
def test_device_reports_version(base_url):
    response = requests.get(f"{base_url}/version", timeout=5)

    assert response.status_code == 200
    assert response.json()["version"] == "1.0.0"


@pytest.mark.parametrize("base_url", BASE_URLS)
def test_device_configuration_can_be_read_and_updated(base_url):
    response = requests.get(f"{base_url}/config", timeout=5)
    assert response.status_code == 200

    original = response.json()
    updated = {
        "sampling_interval_ms": 500,
        "mode": "diagnostic",
    }

    response = requests.post(f"{base_url}/config", json=updated, timeout=5)
    assert response.status_code == 200
    assert response.json() == updated

    response = requests.get(f"{base_url}/config", timeout=5)
    assert response.json() == updated

    # Restore state so tests remain isolated.
    requests.post(f"{base_url}/config", json=original, timeout=5)


@pytest.mark.parametrize("base_url", BASE_URLS)
def test_invalid_configuration_is_rejected(base_url):
    response = requests.post(
        f"{base_url}/config",
        json={"sampling_interval_ms": 0, "mode": "normal"},
        timeout=5,
    )

    assert response.status_code == 400
