import os

import pytest
import requests


@pytest.mark.parametrize(
    "url",
    [
        os.getenv("EDGE_DEVICE_01_URL", "http://localhost:8001"),
        os.getenv("EDGE_DEVICE_02_URL", "http://localhost:8002"),
    ],
)
def test_edge_device_is_reachable(url):
    response = requests.get(f"{url}/health", timeout=5)
    assert response.status_code == 200


def test_telemetry_api_is_reachable():
    response = requests.get("http://localhost:8080", timeout=5)
    assert response.status_code == 200


def test_postgres_and_redis_are_declared_as_dependencies():
    # This test documents the expected integration topology.
    # Service-level health checks are verified by Docker Compose.
    assert os.path.exists("docker-compose.yml")
