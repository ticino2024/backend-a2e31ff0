"""Health check endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.common import HealthCheckResponse
from app.db.session import get_db
from app.services.redis_service import redis_service
from app.core.config import settings


router = APIRouter()


@router.get(
    "/health",
    response_model=HealthCheckResponse,
    summary="Health check",
    description="Check the health status of the API and its dependencies"
)
async def health_check(db: AsyncSession = Depends(get_db)):
    """Health check endpoint."""
    
    # Check database connection
    try:
        await db.execute("SELECT 1")
        db_status = "healthy"
    except Exception:
        db_status = "unhealthy"
    
    # Check Redis connection
    try:
        if redis_service.redis:
            await redis_service.redis.ping()
            redis_status = "healthy"
        else:
            redis_status = "disconnected"
    except Exception:
        redis_status = "unhealthy"
    
    return HealthCheckResponse(
        status="healthy" if db_status == "healthy" and redis_status in ["healthy", "disconnected"] else "unhealthy",
        version=settings.APP_VERSION,
        database=db_status,
        redis=redis_status
    )
