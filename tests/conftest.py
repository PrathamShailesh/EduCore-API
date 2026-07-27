import pytest
from fastapi.testclient import TestClient

from app.db.session import Base, engine
from app.main import app


@pytest.fixture(autouse=True)
def database():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture
def client():
    return TestClient(app)


def auth_header(client, role="teacher", email="teacher@example.com"):
    client.post("/auth/register", json={"name": "Test User", "email": email, "password": "correct-horse-battery", "role": role})
    token = client.post("/auth/login", json={"email": email, "password": "correct-horse-battery"}).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
