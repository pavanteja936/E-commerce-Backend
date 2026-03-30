from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, dependencies

router = APIRouter()

@router.post("/add")
def add_to_cart(item: schemas.CartAdd,
                user_id: int = Depends(dependencies.get_current_user),
                db: Session = Depends(dependencies.get_db)):
    product = db.query(models.Product).filter(models.Product.id == item.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if item.quantity <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be greater than 0")
    if product.stock < item.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock available")

    cart = models.CartItem(
        user_id=user_id,
        product_id=item.product_id,
        quantity=item.quantity
    )
    db.add(cart)
    db.commit()
    return {"msg": "Added to cart"}

@router.get("/", response_model=list[schemas.CartItemOut])
def view_cart(user_id: int = Depends(dependencies.get_current_user),
              db: Session = Depends(dependencies.get_db)):

    return db.query(models.CartItem).filter(models.CartItem.user_id == user_id).all()
