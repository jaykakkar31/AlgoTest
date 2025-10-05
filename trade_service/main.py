from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import asyncio
import json

from db import TradeDB
from models import TradeUpdate

app = FastAPI()

db = TradeDB()
clients = []

@app.post("/trade")
async def record_trade(trade: TradeUpdate):
    saved_trade = db.add_trade(trade)
    # Broadcast to all connected websocket
    disconnected = []
    for client in clients:
        try:
            await client.send_text(saved_trade.json())
        except:
            disconnected.append(client)
    for client in disconnected:
        clients.remove(client)
    return saved_trade

@app.get("/trades")
def get_trades():
    return db.get_all_trades()

@app.websocket("/ws/trades")
async def websocket_trades(websocket: WebSocket):
    await websocket.accept()
    clients.append(websocket)
    print(f"Client connected. Total clients: {len(clients)}")
    try:
        while True:
            await asyncio.sleep(1)
    except WebSocketDisconnect:
        if websocket in clients:
            clients.remove(websocket)
        print(f"Client disconnected. Total clients: {len(clients)}")
