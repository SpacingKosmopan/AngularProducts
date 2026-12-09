from fastapi import APIRouter, HTTPException, status

from app.database import connect
from app.repositories import orders as repo
from app.schemas import OrderOut, OrderIn

router = APIRouter(prefix="/orders", tags=["orders"])

@router.get("", response_model=list[OrderOut])
def list_orders() -> list[OrderOut]:
    with connect() as conn:
        return repo.list_orders(conn)

@router.get("/{order_id}", response_model=OrderOut)
def get_order(order_id: int) -> OrderOut:
    with connect() as conn:
        order = repo.get_order(conn, order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.post("", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
def post_order(data: OrderIn) -> OrderOut:
    with connect() as conn:
        return repo.create_order(conn, data)
    