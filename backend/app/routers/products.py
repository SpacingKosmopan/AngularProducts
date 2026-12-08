from fastapi import APIRouter, HTTPException

from app.database import connect
from app.repositories import products as repo
from app.schemas import Product

router = APIRouter(prefix="/products", tags=["products"])


@router.get("")
def list_products() -> list[Product]:
    with connect() as conn:
        return repo.list_products(conn)


@router.get("/{product_id}")
def get_product(product_id: int) -> Product:
    with connect() as conn:
        product = repo.get_product(conn, product_id)
    if product is None:
        raise HTTPException(404, "Produkt nie istnieje")
    return product