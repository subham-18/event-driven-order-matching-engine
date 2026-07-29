from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict

from app.common.enums import (
    OrderSide,
    OrderStatus,
    OrderType,
)


class OrderBase(BaseModel):
    symbol: str
    side: OrderSide
    order_type: OrderType
    price: Decimal | None = None
    quantity: int


class OrderCreate(OrderBase):
    pass


class OrderResponse(OrderBase):
    id: int
    remaining_quantity: int
    status: OrderStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
