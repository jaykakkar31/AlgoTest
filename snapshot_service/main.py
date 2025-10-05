from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse
import asyncio
import json

from db import SnapshotDB
from snapshot import get_order_book_snapshot
from models import OrderBookSnapshot

app = FastAPI()

db = SnapshotDB()

@app.websocket("/ws/snapshot")
async def websocket_snapshot(websocket: WebSocket):
    await websocket.accept()
    db.add_snapshot_connection(websocket)
    try:
        while True:
            snapshot: OrderBookSnapshot = await get_order_book_snapshot(5)
            await db.broadcast_snapshot(snapshot.json())
            await asyncio.sleep(1.0)
    except:
        db.remove_snapshot_connection(websocket)

@app.get("/")
async def get():
    html = """
    <html>
        <body>
            <h1>Snapshot Service</h1>
            <p><a href="javascript:void(0)" onclick="startSnapshot()">Connect to Order Book Snapshots</a></p>
            <pre id="output"></pre>
        </body>
        <script>
            let output = document.getElementById("output");
            function log(msg) { output.textContent += msg + "\\n"; }
            function startSnapshot() {
                const ws = new WebSocket("ws://localhost:8002/ws/snapshot");
                ws.onmessage = (event) => log("Snapshot: " + event.data);
            }
        </script>
    </html>
    """
    return HTMLResponse(html)
