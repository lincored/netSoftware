import time
import grpc
from concurrent import futures
import user_pb2
import user_pb2_grpc

class UserService(user_pb2_grpc.UserServiceServicer):
    def GetUser(self, request, context):
        # Имитация БД - 1ms задержка
        time.sleep(0.001)
        
        response = user_pb2.GetUserResponse(
            id=request.id,
            name=f"User{request.id}",
            age=25 + (int(request.id) % 50)
        )
        return response

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=100))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port('[::]:9090')
    server.start()
    print("gRPC server started on port 9090")
    server.wait_for_termination()

if __name__ == '__main__':
    serve()