import grpc
import user_pb2
import user_pb2_grpc
from locust import User, task, between, events
import time

class GrpcUser(User):
    wait_time = between(0.1, 0.5)
    
    def on_start(self):
        self.channel = grpc.insecure_channel('grpc:9090')
        self.stub = user_pb2_grpc.UserServiceStub(self.channel)
    
    @task
    def get_user(self):
        request = user_pb2.GetUserRequest(id=1)
        self.stub.GetUser(request, timeout=1)