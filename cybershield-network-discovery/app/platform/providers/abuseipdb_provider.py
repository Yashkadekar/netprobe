from typing import Dict, Any
from app.platform.connectors.base_connector import BaseConnector
from app.platform.cache.connector_cache import connector_cache
from app.platform.config import platform_config

class AbuseIPDBProvider(BaseConnector):
    def __init__(self):
        super().__init__("abuseipdb", timeout_seconds=5.0)

    async def check_reputation(self, ip: str) -> Dict[str, Any]:
        cache_key = f"abuseipdb:{ip}"
        cached = await connector_cache.get_cached_item(cache_key)
        if cached:
            return cached

        if not platform_config.ABUSEIPDB_API_KEY:
            # Unauthenticated Fallback
            return {"ip": ip, "abuse_confidence_score": 0, "total_reports": 0, "source": "AbuseIPDB Unauthenticated Fallback"}

        url = "https://api.abuseipdb.com/api/v2/check"
        headers = {"Key": platform_config.ABUSEIPDB_API_KEY, "Accept": "application/json"}
        params = {"ipAddress": ip, "maxAgeInDays": 90}

        try:
            raw = await self._execute_http_request(url, headers=headers, params=params)
            data = raw.get("data", {})
            result = {
                "ip": ip,
                "abuse_confidence_score": data.get("abuseConfidenceScore", 0),
                "total_reports": data.get("totalReports", 0),
                "is_whitelisted": data.get("isWhitelisted", True),
                "country_code": data.get("countryCode", "US"),
                "source": "AbuseIPDB API v2"
            }
            await connector_cache.set_cached_item(cache_key, result, platform_config.CACHE_TTL_ABUSEIPDB)
            return result
        except Exception as e:
            print("[ABUSEIPDB ERROR]:", repr(e))
            return {"ip": ip, "abuse_confidence_score": 0, "total_reports": 0, "source": "AbuseIPDB Fallback"}

abuseipdb_provider = AbuseIPDBProvider()
