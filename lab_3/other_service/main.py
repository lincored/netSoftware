from fastapi import FastAPI

app = FastAPI()

@app.get("/other")
def other():
    return {"service": "other"}