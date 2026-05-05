from fastapi import APIRouter
from .network_device import router as network_device_router
from .monitoring import router as monitoring_router

api_router = APIRouter()
api_router.include_router(network_device_router)
api_router.include_router(monitoring_router)

__all__ = ["api_router"]
