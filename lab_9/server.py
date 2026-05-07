from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()

# Все подключенные клиенты
connections = []

@app.get("/")
async def get():
    """Отдаём HTML клиенту"""
    with open("client/index.html", "r", encoding="utf-8") as f:
        html = f.read()
    return HTMLResponse(html)

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    """WebSocket signaling сервер"""
    await ws.accept()
    connections.append(ws)
    try:
        while True:
            data = await ws.receive_text()
            # Пересылаем всем остальным
            for conn in connections:
                if conn != ws:
                    await conn.send_text(data)
    except Exception as e:
        print("WebSocket error:", e)
    finally:
        connections.remove(ws)

if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)
