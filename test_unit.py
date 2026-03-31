from app.main import create_user, get_user, fake_db

def test_create_user():
    fake_db.clear()
    response = create_user(1, "Nika")
    assert response["status"] == "created"
    assert fake_db[1] == "Nika"

def test_get_user():
    fake_db.clear()
    fake_db[2] = "Vlad"
    response = get_user(2)
    assert response["name"] == "Vlad"