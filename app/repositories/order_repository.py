from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.common.enums import OrderStatus
from app.models.order import Order


class OrderRepository:

    def __init__(self, db: Session):
        self.db = db

    def create_order(self, order: Order) -> Order:
        self.db.add(order)
        return order

    def get_order_by_id(self, order_id: int) -> Order | None:
        query = select(Order).where(Order.id == order_id)

        result = self.db.execute(query)

        order = result.scalar_one_or_none()

        return order

    def get_orders(
        self,
        status: OrderStatus | None = None,
        symbol: str | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> List[Order]:

        # Start with the base query
        query = select(Order)

        # Apply filters
        if status:
            query = query.where(Order.status == status)

        if symbol:
            query = query.where(Order.symbol == symbol)

        # Apply ordering and pagination
        query = query.order_by(Order.id)
        query = query.limit(limit)
        query = query.offset(offset)

        # Execute the FINAL query
        result = self.db.execute(query)

        # Convert result into Order objects
        orders = result.scalars().all()

        return orders
