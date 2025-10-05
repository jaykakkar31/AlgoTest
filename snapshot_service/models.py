from pydantic import BaseModel
from typing import List

class TradeUpdate(BaseModel):
    trade_id: int
    price: float
    qty: int
    timestamp: float
    bid_order_id: int
    ask_order_id: int


class OrderBookLevel(BaseModel):
    price: float
    quantity: int


class OrderBookSnapshot(BaseModel):
    bids: List[OrderBookLevel]
    asks: List[OrderBookLevel]
    timestamp: float
    depth: int = 5
