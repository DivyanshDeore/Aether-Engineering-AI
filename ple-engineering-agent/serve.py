"""Minimal WebSocket server scaffold. Adapt protocol to the official PLE kit."""
import os
import uvicorn
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from harness import AgentHarness

app = FastAPI(title="PLE Engineering Agent")
harness = AgentHarness()

@app.get("/health")
async def health():
    return {"status": "ok", "service": "ple-engineering-agent"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            task = await websocket.receive_json()
            result = await harness.run_task(task)
            await websocket.send_json({"type": "result", "result": result})
    except WebSocketDisconnect:
        return

if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("serve:app", host=host, port=port, reload=False)
