from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.common.enums import OrderStatus
from app.db.database import get_db
from app.schemas.order import OrderCreate, OrderResponse
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)) -> OrderResponse:
    service = OrderService(db)
    return service.create_order(order)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order_by_id(order_id: int, db: Session = Depends(get_db)) -> OrderResponse:
    service = OrderService(db)
    return service.get_order_by_id(order_id)


@router.get("/", response_model=list[OrderResponse])
def get_orders(
    status: OrderStatus | None = None,
    symbol: str | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
) -> OrderResponse:
    service = OrderService(db)
    return service.get_orders(status=status, symbol=symbol, limit=limit, offset=offset)
