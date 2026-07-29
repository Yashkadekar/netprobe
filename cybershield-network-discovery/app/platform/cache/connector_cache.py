import json
from typing import Optional, Any
from app.platform.config import platform_config
from app.core.logging import logger

class ConnectorCacheManager:
    def __init__(self):
        self._memory_store: dict = {}

    async def get_cached_item(self, key: str) -> Optional[Any]:
        if not platform_config.CACHE_ENABLED:
            return None
        val = self._memory_store.get(key)
        if val:
            return json.loads(val)
        return None

    async def set_cached_item(self, key: str, value: Any, ttl_seconds: int = 3600):
        if not platform_config.CACHE_ENABLED:
            return
        try:
            self._memory_store[key] = json.dumps(value)
        except Exception as e:
            logger.warning(f"[CACHE] Failed to serialize cache key {key}: {e}")

connector_cache = ConnectorCacheManager()
