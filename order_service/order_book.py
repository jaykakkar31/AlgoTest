import time
import heapq
from typing import Optional
from models import Order, Trade, OrderSide
from db import OrderDB
import requests

class OrderBook:
    def __init__(self, db: OrderDB):
        self.bids = []
        self.asks = []
        self.db = db

    def place_order(self, order_data) -> int:
        order = Order(
            order_id=0,
            price=round(order_data.price, 2),
            quantity=order_data.quantity,
            side=order_data.side
        )
        order_id = self.db.add_order(order)
        if order.side == OrderSide.buy:
            heapq.heappush(self.bids, (-order.price, order_id))
        else:
            heapq.heappush(self.asks, (order.price, order_id))
        self._match_orders()
        return order_id

    def _match_orders(self):
        while self.bids and self.asks:
            bid_price, bid_id = self.bids[0]
            ask_price, ask_id = self.asks[0]
            bid = self.db.get_order(bid_id)
            ask = self.db.get_order(ask_id)
            if not bid or not ask:
                break
            if -bid_price >= ask_price:
                trade_qty = min(bid.quantity - bid.traded_quantity, ask.quantity - ask.traded_quantity)
                trade_price = ask.price
                bid.traded_quantity += trade_qty
                ask.traded_quantity += trade_qty
                if bid.traded_quantity == 0:
                    avg_tp = trade_price
                else:
                    avg_tp = (bid.average_traded_price * (bid.traded_quantity - trade_qty) + trade_price * trade_qty) / bid.traded_quantity
                bid.average_traded_price = avg_tp
                if ask.traded_quantity == 0:
                    avg_ta = trade_price
                else:
                    avg_ta = (ask.average_traded_price * (ask.traded_quantity - trade_qty) + trade_price * trade_qty) / ask.traded_quantity
                ask.average_traded_price = avg_ta
                trade = Trade(
                    trade_id=0,
                    timestamp=time.time(),
                    price=trade_price,
                    qty=trade_qty,
                    bid_order_id=bid.order_id,
                    ask_order_id=ask.order_id,
                )
                self.db.add_trade(trade)
                self.db.update_order(bid)
                self.db.update_order(ask)
                try:
                    requests.post(
                        "http://localhost:8001/trade",
                        json={
                            "price": trade_price,
                            "qty": trade_qty,
                            "bid_order_id": bid.order_id,
                            "ask_order_id": ask.order_id
                        },
                        timeout=1
                    )
                except:
                    pass
                if bid.traded_quantity == bid.quantity:
                    heapq.heappop(self.bids)
                    bid.alive = False
                    self.db.update_order(bid)
                if ask.traded_quantity == ask.quantity:
                    heapq.heappop(self.asks)
                    ask.alive = False
                    self.db.update_order(ask)
            else:
                break

    def modify_order(self, order_id: int, price: float) -> bool:
        order = self.db.get_order(order_id)
        if order is None or not order.alive:
            return False
        order.price = round(price, 2)
        self.db.update_order(order)
        return True

    def cancel_order(self, order_id: int) -> bool:
        order = self.db.get_order(order_id)
        if order and order.alive:
            order.alive = False
            self.db.update_order(order)
            return self.db.cancel_order(order_id)
        return False

    def fetch_order(self, order_id: int) -> Optional[Order]:
        return self.db.get_order(order_id)

    def get_all_orders(self):
        return self.db.get_all_orders()

    def get_all_trades(self):
        return self.db.get_all_trades()
