from datetime import datetime, timezone

from tests.conftest import auth_header

def payload(): return {"title": "Mathematics", "description": "Algebra", "scheduled_at": datetime.now(timezone.utc).isoformat()}

def test_teacher_can_manage_own_session(client):
    teacher = auth_header(client)
    created = client.post("/sessions", headers=teacher, json=payload())
    assert created.status_code == 201
    item = created.json()
    assert client.put(f"/sessions/{item['id']}", headers=teacher, json={"title": "Geometry"}).status_code == 200

def test_teacher_cannot_access_another_teachers_session(client):
    first = auth_header(client, email="first@example.com")
    session_id = client.post("/sessions", headers=first, json=payload()).json()["id"]
    second = auth_header(client, email="second@example.com")
    assert client.get(f"/sessions/{session_id}", headers=second).status_code == 403

def test_parent_cannot_create_session(client):
    parent = auth_header(client, role="parent", email="parent@example.com")
    assert client.post("/sessions", headers=parent, json=payload()).status_code == 403
