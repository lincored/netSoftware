from fastapi import FastAPI
from pydantic import BaseModel
import time
import uvicorn

app = FastAPI()

class User(BaseModel):
    id: int
    name: str
    age: int

@app.get("/api/users/{user_id}")
def get_user(user_id: int):
    # Имитация БД - 1ms задержка
    time.sleep(0.001)
    return User(id=user_id, name=f"User{user_id}", age=25 + (user_id % 50))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)