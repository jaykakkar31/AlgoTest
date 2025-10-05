from models import Order, Trade
from typing import List, Optional, Dict

class OrderDB:
    def __init__(self):
        self.orders: Dict[int, Order] = {}
        self.trades: List[Trade] = []
        self.next_order_id: int = 1
        self.next_trade_id: int = 1

    def add_order(self, order: Order) -> int:
        order.order_id = self.next_order_id
        self.orders[self.next_order_id] = order
        self.next_order_id += 1
        return order.order_id

    def get_order(self, order_id: int) -> Optional[Order]:
        return self.orders.get(order_id)

    def get_all_orders(self) -> List[Order]:
        return list(self.orders.values())

    def update_order(self, order: Order):
        self.orders[order.order_id] = order

    def cancel_order(self, order_id: int) -> bool:
        if order_id in self.orders:
            del self.orders[order_id] # deleting value from dict
            return True
        return False

    def add_trade(self, trade: Trade) -> int:
        trade.trade_id = self.next_trade_id
        self.trades.append(trade)
        self.next_trade_id += 1
        return trade.trade_id

    def get_all_trades(self) -> List[Trade]:
        return self.trades[:]
