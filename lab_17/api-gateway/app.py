from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import grpc

# from generated import task_pb2, task_pb2_grpc
# from generated import user_pb2, user_pb2_grpc


import sys
import os

# Добавляем путь к proto, если нужно
sys.path.append(os.path.join(os.path.dirname(__file__), './generated'))

import task_pb2
import task_pb2_grpc
import user_pb2
import user_pb2_grpc

app = FastAPI()


task_channel = grpc.insecure_channel('task-service:50051')
task_client = task_pb2_grpc.TaskServiceStub(task_channel)

user_channel = grpc.insecure_channel('user-service:50052')
user_client = user_pb2_grpc.UserServiceStub(user_channel)


class TaskCreate(BaseModel):
    title: str


class UserCreate(BaseModel):
    name: str
    email: str


@app.get("/tasks")
def get_tasks():
    response = task_client.GetTasks(task_pb2.Empty())
    return {"tasks": [{"title": t.title} for t in response.tasks]}


@app.post("/tasks")
def create_task(data: TaskCreate):
    response = task_client.CreateTask(
        task_pb2.Task(title=data.title)
    )
    return {"id": response.id}


@app.get("/users")
def get_users():
    response = user_client.GetUsers(user_pb2.Empty())
    return {
        "users": [
            {"id": u.id, "name": u.name, "email": u.email}
            for u in response.users
        ]
    }


@app.post("/users")
def create_user(data: UserCreate):
    response = user_client.CreateUser(
        user_pb2.User(name=data.name, email=data.email)
    )
    return {"id": response.id}
