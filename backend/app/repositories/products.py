from typing import Any, Optional

import psycopg

from app.schemas import OrderIn, OrderOut

def _to_order(row: dict[str, Any]) -> OrderOut:
    return OrderOut(
        id=row["id"],
        customer=row["customer"],
        payment_method=row["payment_method"],
        cart=row["cart"],
        date=row["date"],
    )

def create_order(conn: psycopg.Connection[dict[str, Any]], order_in: OrderIn) -> OrderOut:
    row = conn.execute(
        """
        INSERT INTO orders (customer, payment_method, cart, date)
        VALUES (%s, %s, %s, %s)
        RETURNING *
        """,
        (order_in.customer, order_in.payment_method, order_in.cart, order_in.date),
    ).fetchone()
    return _to_order(row)