from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Order
from ..schemas import OrderCreate

router = APIRouter()

@router.get("/")
def list_orders(db: Session = Depends(get_db)) -> dict:
    orders = db.query(Order).all()
    return {"orders": [
        {"id": o.id, "user_id": o.user_id, "vendor_id": o.vendor_id, "status": o.status, "total_amount": o.total_amount}
        for o in orders
    ]}

@router.post("/")
def create_order(payload: OrderCreate, db: Session = Depends(get_db)) -> dict:
    order = Order(
        user_id=payload.user_id,
        vendor_id=payload.vendor_id,
        status="pending",
        total_amount=0.0,
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return {"order": {"id": order.id, "user_id": order.user_id, "vendor_id": order.vendor_id, "status": order.status, "total_amount": order.total_amount}}