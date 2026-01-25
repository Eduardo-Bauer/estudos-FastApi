import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from aula_fastapi.app import app
from aula_fastapi.models import table_registry


@pytest.fixture
def client():
    return TestClient(app)  # ORGANIZAÇÃO DO TESTE


@pytest.fixture
def session():
    engine = create_engine('sqlite:///:memory:')
    table_registry.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    table_registry.metadata.drop_all(engine)
