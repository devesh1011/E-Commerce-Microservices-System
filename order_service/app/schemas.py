from pydantic import BaseModel
from typing import Optional


class Order(BaseModel):
    id: int
    item_name: str
    quantity: int
    price_per_item: float
    total_price: float
    status: str

    class Config:
        from_attributes = True


class OrderCreate(BaseModel):
    product_id: int
    quantity: int


class OrderUpdate(BaseModel):
    status: Optional[str] = None
    quantity: Optional[int] = None


class OrderResponse(BaseModel):
    id: int
    item_name: str
    quantity: int
    price_per_item: float
    total_price: float
    status: str


class OrderListResponse(BaseModel):
    orders: list[OrderResponse]
    total: int
    page: int
    size: int
    pages: int


class OrderDeleteResponse(BaseModel):
    message: str
    id: int
