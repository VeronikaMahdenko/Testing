# app/main.py
from fastapi import FastAPI

app = FastAPI()

fake_db = {}

@app.post("/users")
def create_user(user_id: int, name: str):
    fake_db[user_id] = name
    return {"status": "created", "user_id": user_id}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in fake_db:
        return {"error": "not found"}
    return {"user_id": user_id, "name": fake_db[user_id]}