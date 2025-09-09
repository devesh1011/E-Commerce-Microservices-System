from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, status
from . import schemas, crud, database

router = APIRouter()


@router.post("/", response_model=schemas.Product)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(database.get_db),
):
    return crud.create_product(db=db, product=product)


@router.get("/{product_id}", response_model=schemas.Product)
def get_product(product_id: int, db: Session = Depends(database.get_db)):
    db_product = crud.get_product(db, product_id=product_id)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return db_product


@router.get("/", response_model=list[schemas.Product])
def get_products(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(database.get_db),
):
    products = crud.get_products(db, skip=skip, limit=limit)
    return products


@router.put("/{product_id}", response_model=schemas.Product)
def update_product(
    product_id: int,
    product_update: schemas.ProductUpdate,
    db: Session = Depends(database.get_db),
):
    db_product = crud.get_product(db, product_id=product_id)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return crud.update_product(db, db_product=db_product, product_update=product_update)


@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(database.get_db)):
    db_product = crud.get_product(db, product_id=product_id)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    crud.delete_product(db, db_product=db_product)
    return {"message": "Product deleted successfully"}
