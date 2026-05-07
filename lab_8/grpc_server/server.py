from concurrent import futures
import time
import grpc
import sys
import os

# Добавляем путь к proto, если нужно
sys.path.append(os.path.join(os.path.dirname(__file__), '../proto'))

import service_pb2
import service_pb2_grpc

PRODUCTS = [
    {"id": "1", "name": "Laptop", "price": 1200.5},
    {"id": "2", "name": "Phone", "price": 699.99},
    {"id": "3", "name": "Monitor", "price": 300.0},
]

class ProductsService(service_pb2_grpc.ProductsServiceServicer):

    def GetProduct(self, request, context):
        for p in PRODUCTS:
            if p["id"] == request.id:
                return service_pb2.ProductResponse(**p)
        context.set_code(grpc.StatusCode.NOT_FOUND)
        context.set_details("Product not found")
        return service_pb2.ProductResponse()

    def SubscribeProducts(self, request, context):
        for i, p in enumerate(PRODUCTS):
            if request.limit and i >= request.limit:
                break
            time.sleep(0.1)
            yield service_pb2.ProductResponse(**p)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    service_pb2_grpc.add_ProductsServiceServicer_to_server(ProductsService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("gRPC server running on 50051")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
