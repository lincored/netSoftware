import grpc
from concurrent import futures

import service_pb2
import service_pb2_grpc


# ===== "БАЗА" =====
users_db = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
]


# ===== СЕРВИС =====
class UsersService(service_pb2_grpc.UsersServiceServicer):

    def GetUser(self, request, context):
        for u in users_db:
            if u["id"] == request.id:
                return service_pb2.GetUserResponse(
                    user=service_pb2.User(
                        id=u["id"],
                        name=u["name"],
                        email=u["email"]
                    )
                )

        context.set_code(grpc.StatusCode.NOT_FOUND)
        context.set_details("User not found")
        return service_pb2.GetUserResponse()


# ===== ЗАПУСК =====
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    service_pb2_grpc.add_UsersServiceServicer_to_server(
        UsersService(), server
    )

    server.add_insecure_port('[::]:50051')
    server.start()

    print("gRPC server started on port 50051")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
