from typing import Any, Optional

import psycopg

from app.schemas import ProductOut

def _to_product(row: dict[str, Any]) -> ProductOut:
    return ProductOut(
        id=row["id"],
        name=row["name"],
        price=float(row["price"]),
        description=row["description"],
        imageSrc=row["image_src"],
    )

def list_products(conn: psycopg.Connection[dict[str, Any]]) -> list[ProductOut]:
    rows = conn.execute("SELECT * FROM products ORDER BY id").fetchall()
    return [_to_product(r) for r in rows]

def get_product(
    conn: psycopg.Connection[dict[str, Any]], product_id: int
) -> Optional[ProductOut]:
    row = conn.execute("SELECT * FROM products WHERE id = %s", (product_id,)).fetchone()
    return _to_product(row) if row else None