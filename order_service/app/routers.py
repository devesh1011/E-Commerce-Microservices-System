from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from . import schemas, crud, database

router = APIRouter()


@router.post("/orders", response_model=schemas.Order)
def create_order(
    order: schemas.OrderCreate,
    db: Session = Depends(database.get_db),
):
    # For now, using a hardcoded user_id. In production, this would come from JWT token
    user_id = 1
    new_order = crud.create_order(db=db, order=order, user_id=user_id)
    if not new_order:
        raise HTTPException(status_code=400, detail="Failed to create order")
    return new_order


@router.get("/orders/{order_id}", response_model=schemas.Order)
def read_order(
    order_id: int,
    db: Session = Depends(database.get_db),
):
    db_order = crud.get_order(db, order_id=order_id)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order


@router.get("/orders", response_model=list[schemas.Order])
def read_orders(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(database.get_db),
):
    orders = crud.get_orders(db, skip=skip, limit=limit)
    return orders


@router.put("/orders/{order_id}", response_model=schemas.Order)
def update_order(
    order_id: int,
    order_update: schemas.OrderUpdate,
    db: Session = Depends(database.get_db),
):
    db_order = crud.update_order(db, order_id=order_id, order_update=order_update)
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order


@router.delete("/orders/{order_id}")
def delete_order(
    order_id: int,
    db: Session = Depends(database.get_db),
):
    success = crud.delete_order(db, order_id=order_id)
    if not success:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": "Order deleted successfully"}
