from sqlalchemy.orm import Session

from app.models.order import Order

class OrderRepository:

    def __init__(self, db: Session):
        self.db = db

    def create_order(self, order: Order) -> Order:
        self.db.add(order)
        return order
