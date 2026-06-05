import pytest

@pytest.fixture
def home_url(base_url: str) -> str:
    return base_url