from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import dependencies, models, schemas

router = APIRouter()


@router.post("/{order_id}", response_model=schemas.PaymentOut)
def pay_for_order(
    order_id: int,
    payload: schemas.PaymentCreate,
    user_id: int = Depends(dependencies.get_current_user),
    db: Session = Depends(dependencies.get_db),
):
    order = (
        db.query(models.Order)
        .filter(models.Order.id == order_id, models.Order.user_id == user_id)
        .first()
    )
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.payment_status == "paid":
        raise HTTPException(status_code=400, detail="Order is already paid")

    payment = models.Payment(
        order_id=order.id,
        user_id=user_id,
        amount=order.total_price,
        status="success",
        method=payload.method,
    )
    db.add(payment)
    order.payment_status = "paid"
    order.status = "paid"
    db.commit()
    db.refresh(payment)
    return payment


@router.get("/", response_model=list[schemas.PaymentOut])
def get_payments(
    user_id: int = Depends(dependencies.get_current_user),
    db: Session = Depends(dependencies.get_db),
):
    return db.query(models.Payment).filter(models.Payment.user_id == user_id).all()
