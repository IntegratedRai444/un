from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_gamification_summary() -> dict:
    return {"xp": 0, "streak": 0, "rewards": []}