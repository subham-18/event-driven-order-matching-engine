from sqlalchemy.orm import Session

from app.common.exceptions import OrderNotFoundException

from app.repositories.order_repository import OrderRepository

from app.schemas.order import OrderCreate

from app.models.order import Order

from app.common.enums import OrderStatus


class OrderService:

    def __init__(self, db: Session):
        self.db = db
        self.repository = OrderRepository(db)

    def create_order(self, order_data: OrderCreate):

        # order = Order(
        #     symbol=order_data.symbol,
        #     side=order_data.side,
        #     order_type=order_data.order_type,
        #     price=order_data.price,
        #     quantity=order_data.quantity,
        # )

        order = Order(**order_data.model_dump())
        order.remaining_quantity = order.quantity
        order.status = OrderStatus.OPEN
        self.repository.create_order(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def get_order_by_id(self, order_id: int) -> Order:

        order = self.repository.get_order_by_id(order_id)

        if order is None:
            raise OrderNotFoundException()

        return order

    def get_orders(
        self,
        status: OrderStatus | None = None,
        symbol: str | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> list[Order]:

        return self.repository.get_orders(
            status=status, symbol=symbol, limit=limit, offset=offset
        )
