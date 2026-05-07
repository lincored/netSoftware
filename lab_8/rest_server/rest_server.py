from fastapi import FastAPI
from time import sleep

app = FastAPI()

PRODUCTS = [
    {"id": "1", "name": "Laptop", "price": 1200.5},
    {"id": "2", "name": "Phone", "price": 699.99},
    {"id": "3", "name": "Monitor", "price": 300.0},
]

@app.get("/api/products")
def get_products():
    sleep(0.05)  # имитация задержки
    return PRODUCTS
