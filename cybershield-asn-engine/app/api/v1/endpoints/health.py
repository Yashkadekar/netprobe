from fastapi import APIRouter
from app.core.config import settings

router = APIRouter()

@router.get("", response_model=dict)
async def health_check():
    """
    GET /api/v1/health
    Readiness & liveness probe endpoint for microservice health verification.
    """
    return {
        "status": "healthy",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "environment": settings.ENVIRONMENT
    }
