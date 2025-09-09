import httpx
from sqlalchemy.orm import Session
from .models import Order
from .schemas import (
    OrderCreate,
    OrderUpdate,
    OrderResponse,
)

USER_SERVICE_URL = "http://user-service:8080"
PRODUCT_SERVICE_URL = "http://product-service:8080"


def validate_user(user_id: int) -> bool:
    try:
        response = httpx.get(f"{USER_SERVICE_URL}/users/{user_id}")
        return response.status_code == 200
    except:
        return False


def get_product_details(product_id: int) -> dict | None:
    try:
        response = httpx.get(f"{PRODUCT_SERVICE_URL}/products/{product_id}")
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None


def validate_product(product_id: int, quantity: int) -> tuple[float, str] | None:
    product = get_product_details(product_id)
    if product and product.get("stock", 0) >= quantity:
        price = product.get("price", 0.0)
        name = product.get("name", "")
        return (price, name)
    return None


def create_order(db: Session, order: OrderCreate, user_id: int) -> Order | None:
    # Validate user
    if not validate_user(user_id):
        return None

    # Validate product and get details
    product_info = validate_product(order.product_id, order.quantity)
    if not product_info:
        return None

    price_per_item, item_name = product_info
    total_price = price_per_item * order.quantity

    db_order = Order(
        item_name=item_name,
        quantity=order.quantity,
        price_per_item=price_per_item,
        total_price=total_price,
        status="pending",
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order


def get_order(db: Session, order_id: int) -> Order | None:
    return db.query(Order).filter(Order.id == order_id).first()


def get_orders(db: Session, skip: int = 0, limit: int = 10) -> list[Order]:
    return db.query(Order).offset(skip).limit(limit).all()


def update_order(db: Session, order_id: int, order_update: OrderUpdate) -> Order | None:
    db_order = get_order(db, order_id)
    if not db_order:
        return None

    if order_update.status is not None:
        db_order.status = order_update.status
    if order_update.quantity is not None:
        db_order.quantity = order_update.quantity
        db_order.total_price = db_order.quantity * db_order.price_per_item

    db.commit()
    db.refresh(db_order)
    return db_order


def delete_order(db: Session, order_id: int) -> bool:
    db_order = get_order(db, order_id)
    if not db_order:
        return False
    db.delete(db_order)
    db.commit()
    return True
