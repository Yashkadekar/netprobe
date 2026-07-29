import json
from typing import Optional, Any
from app.platform.config import platform_config
from app.core.logging import logger

class PlatformRedisManager:
    def __init__(self):
        self._in_memory_cache = {}

    async def get(self, key: str) -> Optional[Any]:
        val = self._in_memory_cache.get(key)
        if val:
            return json.loads(val)
        return None

    async def set(self, key: str, value: Any, expire_seconds: int = 3600) -> bool:
        self._in_memory_cache[key] = json.dumps(value)
        return True

platform_redis = PlatformRedisManager()
