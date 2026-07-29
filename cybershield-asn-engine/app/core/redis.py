import json
from typing import Optional, Any
import redis.asyncio as aioredis
from app.core.config import settings
from app.core.logging import logger

class RedisCacheManager:
    def __init__(self):
        self.redis_client: Optional[aioredis.Redis] = None

    async def init_redis(self):
        try:
            self.redis_client = aioredis.from_url(
                settings.REDIS_URL,
                decode_responses=True,
                socket_timeout=2.0
            )
            await self.redis_client.ping()
            logger.info("Connected to Redis successfully.")
        except Exception as e:
            logger.warning(f"Redis not reachable ({e}). Operating with in-memory fallback.")
            self.redis_client = None

    async def get(self, key: str) -> Optional[Any]:
        if not self.redis_client:
            return None
        try:
            val = await self.redis_client.get(key)
            if val:
                return json.loads(val)
        except Exception as e:
            logger.warning(f"Redis get error for key '{key}': {e}")
        return None

    async def set(self, key: str, value: Any, ttl: int = settings.CACHE_TTL_SECONDS) -> bool:
        if not self.redis_client:
            return False
        try:
            payload = json.dumps(value)
            await self.redis_client.set(key, payload, ex=ttl)
            return True
        except Exception as e:
            logger.warning(f"Redis set error for key '{key}': {e}")
            return False

    async def delete(self, key: str) -> bool:
        if not self.redis_client:
            return False
        try:
            await self.redis_client.delete(key)
            return True
        except Exception as e:
            logger.warning(f"Redis delete error for key '{key}': {e}")
            return False

    async def flush_all(self) -> bool:
        if not self.redis_client:
            return False
        try:
            await self.redis_client.flushdb()
            return True
        except Exception as e:
            logger.warning(f"Redis flush error: {e}")
            return False

cache_manager = RedisCacheManager()
