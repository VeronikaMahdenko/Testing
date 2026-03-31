from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_get_user():
    res1 = client.post("/users", params={"user_id": 10, "name": "Oleh"})
    assert res1.status_code == 200

    user_id = res1.json()["user_id"]

    res2 = client.get(f"/users/{user_id}")
    assert res2.status_code == 200
    assert res2.json()["name"] == "Oleh"