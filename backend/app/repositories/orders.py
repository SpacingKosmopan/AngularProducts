from typing import Any, Optional

import psycopg

from app.schemas import OrderIn, OrderOut

def _to_order(row: dict[str, Any]) -> OrderOut:
    return OrderOut(
        id=row["id"],
        payment_method=row["payment_method"],
        cart=row["cart"],
        date=row["date"],
        firstName=row["first_name"],
        lastName=row["last_name"],
        postalCode=row["postal_code"],
        city=row["city"],
        email=row["email"],
        address=row["address"],
    )

def list_orders(conn: psycopg.Connection[dict[str, Any]]) -> list[OrderOut]:
    rows = conn.execute("SELECT * FROM orders ORDER BY id").fetchall()
    return [_to_order(r) for r in rows]

def get_order(
    conn: psycopg.Connection[dict[str, Any]], order_id: int
) -> Optional[OrderOut]:
    row = conn.execute("SELECT * FROM orders WHERE id = %s", (order_id,)).fetchone()
    return _to_order(row) if row else None

def create_order(conn: psycopg.Connection[dict[str, Any]], order_in: OrderIn) -> OrderOut:
    row = conn.execute(
        """
        INSERT INTO orders
            (first_name, last_name, postal_code, city, email, address,
             payment_method, cart, date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING *
        """,
        (
            order_in.first_name,
            order_in.last_name,
            order_in.postal_code,
            order_in.city,
            order_in.email,
            order_in.address,
            order_in.payment_method,
            psycopg.types.json.Jsonb(
                [item.model_dump(by_alias=True) for item in order_in.cart]
            ),
            order_in.date,
        ),
    ).fetchone()
    if row is None:
        raise RuntimeError("Creating the order returned no row")
    return _to_order(row)