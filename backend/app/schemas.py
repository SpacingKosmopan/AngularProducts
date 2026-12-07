from pydantic import BaseModel, ConfigDict, Field
from typing import Literal, Optional

class ProductCreate(BaseModel): # POST body
    name: str
    price: float
    image_src: Optional[str] = None
    description: str
    reviews: list[Review] = []

class Product(ProductCreate): # response + wygenerowane id przez bazę danych
    id: int
    model_config = ConfigDict(from_attributes=True)

class OrderCreate(BaseModel):
    customer_id: int
    date: str
    cart: list[OrderItem] 
    payment_method: str

class Order(OrderCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int
    unit_price: float

class OrderItem(OrderItemCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class Review(BaseModel):
    id: int
    value: int
    content: str

class CustomerCreate(BaseModel):
    name: str
    customer: str
    adress: str
    phone: str
    email: str

class Customer(CustomerCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)