from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, dependencies

router = APIRouter()

@router.post("/", response_model=schemas.ProductOut)
def create_product(product: schemas.ProductCreate, db: Session = Depends(dependencies.get_db)):
    p = models.Product(**product.dict())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

@router.get("/", response_model=list[schemas.ProductOut])
def get_products(db: Session = Depends(dependencies.get_db)):
    return db.query(models.Product).all()


@router.patch("/{product_id}/inventory", response_model=schemas.ProductOut)
def update_inventory(
    product_id: int,
    payload: schemas.InventoryUpdate,
    db: Session = Depends(dependencies.get_db),
):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if payload.stock < 0:
        raise HTTPException(status_code=400, detail="Stock cannot be negative")

    product.stock = payload.stock
    db.commit()
    db.refresh(product)
    return product
