from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, dependencies
from .. import schemas

router = APIRouter()

@router.post("/")
def create_order(user_id: int = Depends(dependencies.get_current_user),
                 db: Session = Depends(dependencies.get_db)):

    cart_items = db.query(models.CartItem).filter(models.CartItem.user_id == user_id).all()
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    total = 0
    for item in cart_items:
        product = db.query(models.Product).get(item.product_id)
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        if product.stock < item.quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Not enough stock for product {product.id}",
            )
        total += product.price * item.quantity

    order = models.Order(
        user_id=user_id,
        total_price=total,
        status="created",
        payment_status="pending",
    )
    db.add(order)

    for item in cart_items:
        product = db.query(models.Product).get(item.product_id)
        product.stock -= item.quantity
        db.delete(item)

    db.commit()
    return {"msg": "Order placed", "total": total}

@router.get("/", response_model=list[schemas.OrderOut])
def get_orders(user_id: int = Depends(dependencies.get_current_user),
               db: Session = Depends(dependencies.get_db)):

    return db.query(models.Order).filter(models.Order.user_id == user_id).all()
