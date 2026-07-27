from tests.conftest import auth_header

def test_register_and_login(client):
    headers = auth_header(client)
    assert headers["Authorization"].startswith("Bearer ")
    assert client.post("/auth/login", json={"email": "teacher@example.com", "password": "bad"}).status_code == 401
