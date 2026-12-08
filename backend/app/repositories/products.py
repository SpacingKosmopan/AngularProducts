from typing import Optional

import psycopg

from app.schemas import ProductOut

def _to_product(row: dict) -> ProductOut:
    return ProductOut(
        id=row["id"],
        name=row["name"],
        price=float(row["price"]),
        description=row["description"],
        imageSrc=row["image_url"],
        reviews=row["reviews"]
    )

def list_products(conn: psycopg.Connection) -> list[ProductOut]:
    rows = conn.execute("SELECT * FROM products ORDER BY id").fetchall()
    return [_to_product(r) for r in rows]

def get_product(conn: psycopg.Connection, product_id: int) -> Optional[ProductOut]:
    row = conn.execute("SELECT * FROM products WHERE id = %s", (product_id,)).fetchone()
    return _to_product(row) if row else None