from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import Vendor
from ..schemas import VendorCreate

router = APIRouter()

@router.get("/")
def list_vendors(db: Session = Depends(get_db)) -> dict:
    vendors = db.query(Vendor).all()
    return {"vendors": [
        {"id": v.id, "name": v.name, "category": v.category, "active": v.active}
        for v in vendors
    ]}

@router.post("/")
def create_vendor(payload: VendorCreate, db: Session = Depends(get_db)) -> dict:
    vendor = Vendor(name=payload.name, category=payload.category, active=True)
    db.add(vendor)
    db.commit()
    db.refresh(vendor)
    return {"vendor": {"id": vendor.id, "name": vendor.name, "category": vendor.category, "active": vendor.active}}