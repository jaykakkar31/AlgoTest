import asyncio
from typing import List, Dict
from models import OrderBookSnapshot, OrderBookLevel, TradeUpdate

async def get_order_book_snapshot(depth: int = 5) -> OrderBookSnapshot:
    bids = [
        OrderBookLevel(price=100.0 - i * 0.1, quantity=10 - i) for i in range(depth)
    ]
    asks = [
        OrderBookLevel(price=100.0 + i * 0.1, quantity=10 - i) for i in range(depth)
    ]
    return OrderBookSnapshot(
        bids=bids,
        asks=asks,
        timestamp=asyncio.get_event_loop().time(),
        depth=depth
    )
