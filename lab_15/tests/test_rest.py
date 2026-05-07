from locust import HttpUser, task, between
import time

class RestUser(HttpUser):
    wait_time = between(0.1, 0.5)
    
    @task
    def get_user(self):
        self.client.get("/api/users/1")