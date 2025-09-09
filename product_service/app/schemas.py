from pydantic import BaseModel
from typing import Optional


class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int = 0


class ProductCreate(ProductBase):
    category: Optional[str] = None
    image_url: Optional[str] = None


class ProductUpdate(ProductBase):
    category: Optional[str] = None
    image_url: Optional[str] = None


class Product(ProductBase):
    id: int
    category: Optional[str] = None
    image_url: Optional[str] = None

    class Config:
        from_attributes = True


class ProductDelete(BaseModel):
    id: int
