from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Delivery
from ..schemas import DeliveryCreate

router = APIRouter()

@router.get("/")
def list_deliveries(db: Session = Depends(get_db)) -> dict:
    deliveries = db.query(Delivery).all()
    return {"deliveries": [
        {"id": d.id, "order_id": d.order_id, "status": d.status, "courier_name": d.courier_name, "eta_minutes": d.eta_minutes}
        for d in deliveries
    ]}

@router.post("/")
def create_delivery(payload: DeliveryCreate, db: Session = Depends(get_db)) -> dict:
    delivery = Delivery(
        order_id=payload.order_id,
        courier_name=payload.courier_name,
        eta_minutes=payload.eta_minutes,
        status="assigned",
    )
    db.add(delivery)
    db.commit()
    db.refresh(delivery)
    return {"delivery": {"id": delivery.id, "order_id": delivery.order_id, "status": delivery.status, "courier_name": delivery.courier_name, "eta_minutes": delivery.eta_minutes}}