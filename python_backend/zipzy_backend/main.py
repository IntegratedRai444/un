from fastapi import APIRouter

router = APIRouter()

# Sub-routers are optional at boot; import defensively
try:
    from .routers.categories import router as categories_router
    router.include_router(categories_router, prefix="/categories", tags=["zipzy:categories"])
except Exception:
    pass

try:
    from .routers.vendors import router as vendors_router
    router.include_router(vendors_router, prefix="/vendors", tags=["zipzy:vendors"])
except Exception:
    pass

try:
    from .routers.items import router as items_router
    router.include_router(items_router, prefix="/items", tags=["zipzy:items"])
except Exception:
    pass

try:
    from .routers.orders import router as orders_router
    router.include_router(orders_router, prefix="/orders", tags=["zipzy:orders"])
except Exception:
    pass

try:
    from .routers.deliveries import router as deliveries_router
    router.include_router(deliveries_router, prefix="/deliveries", tags=["zipzy:deliveries"])
except Exception:
    pass

try:
    from .routers.gamification import router as gamification_router
    router.include_router(gamification_router, prefix="/gamification", tags=["zipzy:gamification"])
except Exception:
    pass

@router.get("/health")
def zipzy_health() -> dict:
    return {"service": "zipzy", "status": "ok"}