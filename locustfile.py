from locust import HttpUser, task

class UserBehavior(HttpUser):

    @task
    def complex_flow(self):
        response = self.client.post("/users", params={
            "user_id": 100,
            "name": "TestUser"
        })

        user_id = response.json()["user_id"]

        self.client.get(f"/users/{user_id}")