from pydantic import BaseModel
from enum import Enum

class OrderSide(int, Enum):
    buy = 1
    sell = -1

class Order(BaseModel):
    order_id: int
    price: float
    quantity: int
    side: OrderSide
    traded_quantity: int = 0
    average_traded_price: float = 0.0
    alive: bool = True

class OrderRequest(BaseModel):
    price: float
    quantity: int
    side: OrderSide

class OrderModifyRequest(BaseModel):
    price: float

class Trade(BaseModel):
    trade_id: int
    timestamp: float
    price: float
    qty: int
    bid_order_id: int
    ask_order_id: int
