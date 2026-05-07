import grpc
from concurrent import futures

import sys
import os

# Добавляем путь к proto, если нужно
sys.path.append(os.path.join(os.path.dirname(__file__), './generated'))

import user_pb2
import user_pb2_grpc

# from generated import user_pb2, user_pb2_grpc

users = []
current_id = 1


class UserService(user_pb2_grpc.UserServiceServicer):

    def GetUsers(self, request, context):
        return user_pb2.UserList(users=users)

    def CreateUser(self, request, context):
        global current_id

        user = user_pb2.User(
            id=current_id,
            name=request.name,
            email=request.email
        )

        users.append(user)
        current_id += 1

        return user_pb2.UserResponse(id=user.id)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    user_pb2_grpc.add_UserServiceServicer_to_server(
        UserService(), server
    )

    server.add_insecure_port('[::]:50052')
    print("User Service running on port 50052")

    server.start()
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
