from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_categories() -> dict:
    return {"categories": ["food", "groceries", "medicines", "parcels", "stationery"]}

@router.get("/ping")
def ping() -> dict:
    return {"ok": True}