from typing import Dict, Any
from app.platform.connectors.base_connector import BaseConnector
from app.platform.cache.connector_cache import connector_cache
from app.platform.config import platform_config

class RDAPProvider(BaseConnector):
    def __init__(self):
        super().__init__("rdap", timeout_seconds=5.0)

    async def get_whois(self, target: str) -> Dict[str, Any]:
        cache_key = f"rdap:{target}"
        cached = await connector_cache.get_cached_item(cache_key)
        if cached:
            return cached

        # Handle private RFC-1918 addresses
        if target.startswith("192.168.") or target.startswith("10.") or target.startswith("172.16."):
            return {
                "handle": f"NET-LOCAL-{target}",
                "name": "Private Network Scope",
                "country": "Local",
                "type": "RFC-1918 PRIVATE",
                "source": "Local Scope"
            }

        clean_target = target.upper().replace("AS", "") if target.upper().startswith("AS") else target
        url = f"https://rdap.org/ip/{clean_target}" if "." in target else f"https://rdap.org/autnum/{clean_target}"

        try:
            raw = await self._execute_http_request(url)
            res = {
                "handle": raw.get("handle", f"NET-{target}"),
                "name": raw.get("name", "Unknown Network Block"),
                "country": raw.get("country", "Unknown"),
                "type": raw.get("type", "WHOIS RECORD"),
                "source": "RDAP WHOIS Live API"
            }
            await connector_cache.set_cached_item(cache_key, res, platform_config.CACHE_TTL_RDAP)
            return res
        except Exception:
            return {
                "handle": f"NET-{target}",
                "name": "Unknown Network Owner",
                "country": "Unknown",
                "type": "UNKNOWN",
                "source": "RDAP Query Unreachable"
            }

rdap_provider = RDAPProvider()
