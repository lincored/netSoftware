from fastapi import FastAPI

app = FastAPI()

@app.get("/devices")
def get_devices():
    return {"service": "devices", "data": []}
