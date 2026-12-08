from typing import Optional

import psycopg

from app.schemas import Product


def _to_product(row: dict) -> Product:
    return Product(
        id=row["id"],
        name=row["name"],
        price=float(row["price"]),
        description=row["description"],
        image=row["image_url"],
        rating=float(row["rating"]) if row["rating"] is not None else None,
    )


def list_products(conn: psycopg.Connection) -> list[Product]:
    rows = conn.execute("SELECT * FROM products ORDER BY id").fetchall()
    return [_to_product(r) for r in rows]


def get_product(conn: psycopg.Connection, product_id: int) -> Optional[Product]:
    row = conn.execute("SELECT * FROM products WHERE id = %s", (product_id,)).fetchone()
    return _to_product(row) if row else None