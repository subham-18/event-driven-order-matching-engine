from collections import deque
from decimal import Decimal
from app.common.enums import OrderSide


class OrderBook:

    def __init__(self):
        self.bids = {}
        self.asks = {}

    def add_order(self, order):
        if order.side == OrderSide.BUY:
            book = self.bids
        else:
            book = self.asks

        if order.price not in book:
            book[order.price] = deque()

        book[order.price].append(order)

    def remove_order():
        pass

    def best_bid():
        pass

    def best_ask():
        pass

    def get_orders_at_price():
        pass


book  = OrderBook()

book.add_order({180})