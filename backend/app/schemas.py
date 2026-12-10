from pydantic import BaseModel, ConfigDict, Field
from typing import Literal, Optional

class ProductIn(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    name: str = Field(min_length=1)
    price: float = Field(ge=0)
    image_src: Optional[str] = Field(alias="imageSrc")
    description: str = Field(min_length=1)
    reviews: list[Review] = Field()

class ProductOut(BaseModel):
    id: int
    name: str
    price: float
    image_src: Optional[str] = Field(alias="imageSrc")
    description: str
    reviews: list[Review] = Field(default_factory=list)

class OrderIn(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    first_name: str = Field(alias="firstName", min_length=1)
    last_name: str = Field(alias="lastName", min_length=1)
    address: str = Field(min_length=1)
    postal_code: str = Field(alias="postalCode", pattern=r"^\d{2}-\d{3}$")
    city: str = Field(min_length=1)
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+.[^@\s]+$")

    payment_method: Literal["blik", "on_delivery", "bank_account"] = Field(alias="paymentMethod")
    cart: list[OrderItemIn] = Field(min_length=1)
    date: str = Field()

class OrderOut(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: int
    payment_method: Literal["blik", "bank_account", "on_delivery", "card"] = Field(
        serialization_alias="paymentMethod"
    )
    cart: list[OrderItemIn] = Field(min_length=1)
    date: str

    first_name: str = Field(alias="firstName", min_length=1)
    last_name: str = Field(alias="lastName", min_length=1)
    address: str = Field(min_length=1)
    postal_code: str = Field(alias="postalCode", pattern=r"^\d{2}-\d{3}$")
    city: str = Field(min_length=1)
    email: str = Field(pattern=r"^[^@\s]+@[^@\s]+.[^@\s]+$")

class OrderItemIn(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    product_id: int = Field(alias="productId")
    quantity: int = Field(gt=0)

class OrderItemOut(BaseModel):
    id: int
    product_id: int = Field(serialization_alias="productId")
    quantity: int 

class Review(BaseModel):
    id: int
    value: int
    content: str