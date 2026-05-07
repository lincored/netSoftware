import requests, grpc, time, threading
from concurrent.futures import ThreadPoolExecutor
import user_pb2
import user_pb2_grpc

def rest_worker(_):
    count = 0
    end = time.time() + 10
    while time.time() < end:
        try:
            requests.get("http://localhost:8080/api/users/1", timeout=0.5)
            count += 1
        except: pass
    return count

def grpc_worker(_):
    ch = grpc.insecure_channel("localhost:9090")
    stub = user_pb2_grpc.UserServiceStub(ch)
    count = 0
    end = time.time() + 10
    while time.time() < end:
        try:
            stub.GetUser(user_pb2.GetUserRequest(id=1), timeout=1)
            count += 1
        except: pass
    ch.close()
    return count

def bench(name, worker, concurrencies):
    for c in concurrencies:
        with ThreadPoolExecutor(c) as ex:
            results = list(ex.map(worker, range(c)))
        rps = sum(results) / 10
        print(f"{name} c={c}: {rps:.0f} RPS")
        open(f"{name.lower()}_c{c}.log", "w").write(str(rps))

bench("REST", rest_worker, [1,10,50,100])
bench("gRPC", grpc_worker, [1,10,50,100])