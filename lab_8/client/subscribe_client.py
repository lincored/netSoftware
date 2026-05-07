import grpc
import products_pb2
import products_pb2_grpc

def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = products_pb2_grpc.ProductsServiceStub(channel)
        print("Subscribing to products...")
        for product in stub.SubscribeProducts(products_pb2.SubscribeRequest(limit=3)):
            print(f"Product update: {product.id} | {product.name} | {product.price}")

if __name__ == "__main__":
    run()
