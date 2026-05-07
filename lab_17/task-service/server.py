import grpc
from concurrent import futures

import sys
import os

# Добавляем путь к proto, если нужно
sys.path.append(os.path.join(os.path.dirname(__file__), './generated'))

import task_pb2
import task_pb2_grpc

tasks = []
current_id = 1


class TaskService(task_pb2_grpc.TaskServiceServicer):

    def GetTasks(self, request, context):
        return task_pb2.TaskList(tasks=tasks)

    def CreateTask(self, request, context):
        global current_id

        task = task_pb2.Task(
            title=request.title
        )

        tasks.append(task)
        current_id += 1

        return task_pb2.TaskResponse(id=current_id - 1)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    task_pb2_grpc.add_TaskServiceServicer_to_server(
        TaskService(), server
    )

    server.add_insecure_port('[::]:50051')
    print("Task Service running on 50051")

    server.start()
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
