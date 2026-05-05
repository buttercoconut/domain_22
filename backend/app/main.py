from fastapi import FastAPI
from .api import router as api_router

app = FastAPI(title="Network Management System API")

app.include_router(api_router, prefix="/api")

# Optional: health check
@app.get("/health")
async def health_check():
    return {"status": "ok"}
