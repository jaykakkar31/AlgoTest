from models import TradeUpdate, Trade
from typing import List
import time

class TradeDB:
    def __init__(self):
        self.trades: List[Trade] = []
        self.next_id: int = 1

    def add_trade(self, trade: TradeUpdate) -> Trade:
        new_trade = Trade(
            trade_id=self.next_id,
            price=trade.price,
            qty=trade.qty,
            bid_order_id=trade.bid_order_id,
            ask_order_id=trade.ask_order_id,
            timestamp=time.time()
        )
        self.trades.append(new_trade)
        self.next_id += 1
        return new_trade

    def get_all_trades(self) -> List[Trade]:
        return self.trades[:]
