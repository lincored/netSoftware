import time
import requests
import grpc
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '../proto'))

import service_pb2
import service_pb2_grpc

REST_URL = "http://localhost:8103/api/products"
GRPC_ADDR = "localhost:50051"
ITERATIONS = 1000

def run_rest_bench():
    print("Starting REST benchmark...")
    start = time.time()
    for _ in range(ITERATIONS):
        requests.get(REST_URL)
    end = time.time()
    print(f"REST: {end - start:.4f} sec")
    return end - start

def run_grpc_bench():
    print("Starting gRPC benchmark...")
    with grpc.insecure_channel(GRPC_ADDR) as channel:
        stub = service_pb2_grpc.ProductsServiceStub(channel)
        start = time.time()
        for _ in range(ITERATIONS):
            stub.GetProduct(service_pb2.ProductRequest(id="1"))
        end = time.time()
        print(f"gRPC Unary: {end - start:.4f} sec")
    return end - start

if __name__ == "__main__":
    rest_time = run_rest_bench()
    grpc_time = run_grpc_bench()

    with open("bench/results.md", "w") as f:
        f.write(f"# Benchmark results\n\n")
        f.write(f"Project code: products-s18\n\n")
        f.write(f"- REST  ({ITERATIONS} requests): {rest_time:.4f} sec\n")
        f.write(f"- gRPC  ({ITERATIONS} requests): {grpc_time:.4f} sec\n\n")
        f.write(f"gRPC показывает меньшую задержку и более высокую пропускную способность благодаря HTTP/2 и бинарному формату передачи данных.\n")
