from fastapi import APIRouter
from app.core.redis import cache_manager

router = APIRouter()

@router.get("", response_model=dict)
async def get_cache_status():
    """
    GET /api/v1/cache
    Returns Redis cache status and connection health.
    """
    is_active = cache_manager.redis_client is not None
    return {
        "status": "connected" if is_active else "fallback_mode",
        "redis_active": is_active,
        "engine": "Redis Async Cache Manager"
    }

@router.delete("/purge", response_model=dict)
async def purge_cache():
    """
    DELETE /api/v1/cache/purge
    Purges all cached WHOIS, BGP, ASN, and AI threat records.
    """
    success = await cache_manager.flush_all()
    return {
        "success": success,
        "message": "Redis intelligence cache purged successfully." if success else "Cache operates in memory or unavailable."
    }
