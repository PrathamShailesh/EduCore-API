from datetime import datetime, timezone

from tests.conftest import auth_header

def test_trigger_enqueues_evaluation(client, monkeypatch):
    calls = []
    class Queue:
        def enqueue(self, *args): calls.append(args)
    monkeypatch.setattr("app.services.evaluations.get_evaluation_queue", lambda: Queue())
    teacher = auth_header(client)
    session_id = client.post("/sessions", headers=teacher, json={"title": "Science", "scheduled_at": datetime.now(timezone.utc).isoformat()}).json()["id"]
    response = client.post(f"/evaluations/{session_id}/trigger", headers=teacher)
    assert response.status_code == 202
    assert response.json()["status"] == "queued"
    assert calls
