import grpc
import service_pb2
import service_pb2_grpc


def run():
    channel = grpc.insecure_channel("localhost:50051")

    stub = service_pb2_grpc.UsersServiceStub(channel)

    # отправляем запрос
    response = stub.GetUser(
        service_pb2.GetUserRequest(id=1)
    )

    print("User:")
    print("id:", response.user.id)
    print("name:", response.user.name)
    print("email:", response.user.email)


if __name__ == "__main__":
    run()
