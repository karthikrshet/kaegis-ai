from typing import Any

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter(prefix="/realtime", tags=["Realtime Collaboration Engine"])


class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: dict[str, Any]):
        for connection in self.active_connections:
            await connection.send_json(message)


manager = ConnectionManager()


@router.websocket("/ws/collaboration")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for live workspace presence, live prompt editing, and real-time agent execution streaming."""
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_json()
            await manager.broadcast(
                {
                    "type": "WORKSPACE_PRESENCE_UPDATE",
                    "user": data.get("user", "Anonymous"),
                    "cursor": data.get("cursor"),
                    "timestamp": data.get("timestamp"),
                }
            )
    except WebSocketDisconnect:
        manager.disconnect(websocket)
