from typing import List
from fastapi import WebSocket
import asyncio
import json

class SnapshotDB:
    def __init__(self):
        self.snapshot_connections: List[WebSocket] = []

    def add_snapshot_connection(self, websocket: WebSocket):
        self.snapshot_connections.append(websocket)

    def remove_snapshot_connection(self, websocket: WebSocket):
        if websocket in self.snapshot_connections:
            self.snapshot_connections.remove(websocket)

    async def broadcast_snapshot(self, data: dict):
        disconnected = []
        for ws in self.snapshot_connections:
            try:
                await ws.send_text(data)
            except:
                disconnected.append(ws)
        for ws in disconnected:
            self.remove_snapshot_connection(ws)
