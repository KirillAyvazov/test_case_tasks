import pytest
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

from src.main import app
from src.repository.repo import repo


@pytest.fixture(scope="session")
def test_app():
    return TestClient(app)
