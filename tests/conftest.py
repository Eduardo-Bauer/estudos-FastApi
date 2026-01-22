import pytest
from fastapi.testclient import TestClient

from aula_fastapi.app import app


@pytest.fixture
def client():
    return TestClient(app)  # ORGANIZAÇÃO DO TESTE
