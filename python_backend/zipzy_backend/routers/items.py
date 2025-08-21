from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Item
from ..schemas import ItemCreate

router = APIRouter()

@router.get("/")
def list_items(db: Session = Depends(get_db)) -> dict:
    items = db.query(Item).all()
    return {"items": [
        {"id": i.id, "vendor_id": i.vendor_id, "name": i.name, "price": i.price, "available": i.available}
        for i in items
    ]}

@router.post("/")
def create_item(payload: ItemCreate, db: Session = Depends(get_db)) -> dict:
    item = Item(
        vendor_id=payload.vendor_id,
        name=payload.name,
        description=payload.description,
        price=payload.price,
        category=payload.category,
        available=True,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return {"item": {"id": item.id, "vendor_id": item.vendor_id, "name": item.name, "price": item.price, "available": item.available}}