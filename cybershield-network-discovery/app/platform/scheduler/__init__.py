from app.platform.scheduler.scheduler import background_scheduler

class WebSocketConnectionManager:
    def __init__(self):
        self.active_connections = []

    async def connect(self, websocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast_log(self, log_message):
        for connection in list(self.active_connections):
            try:
                await connection.send_json(log_message)
            except Exception:
                self.disconnect(connection)

ws_manager = WebSocketConnectionManager()

__all__ = ["background_scheduler", "ws_manager"]
