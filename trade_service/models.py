from pydantic import BaseModel
import time

class TradeUpdate(BaseModel):
    price: float
    qty: int
    bid_order_id: int
    ask_order_id: int

class Trade(BaseModel):
    trade_id: int
    price: float
    qty: int
    bid_order_id: int
    ask_order_id: int
    timestamp: float
