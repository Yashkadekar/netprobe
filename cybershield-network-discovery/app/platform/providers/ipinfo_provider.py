from typing import Optional, Dict, Any
from app.platform.connectors.base_connector import BaseConnector
from app.platform.cache.connector_cache import connector_cache
from app.platform.config import platform_config
from app.platform.connectors.schemas import IPProfile

class IPInfoProvider(BaseConnector):
    def __init__(self):
        super().__init__("ipinfo", timeout_seconds=5.0)

    async def get_ip_details(self, ip: str) -> IPProfile:
        cache_key = f"ipinfo:{ip}"
        cached = await connector_cache.get_cached_item(cache_key)
        if cached:
            return IPProfile(**cached)

        # Check if private IP (RFC-1918)
        if ip.startswith("192.168.") or ip.startswith("10.") or ip.startswith("172.16.") or ip == "127.0.0.1":
            profile = IPProfile(
                ip=ip,
                asn="RFC-1918",
                organization="Private Enterprise Network",
                country="Local",
                city="Internal Subnet",
                hostname=f"host-{ip.replace('.', '-')}.local",
                source="Internal Scope Validation"
            )
            return profile

        url = f"https://ipinfo.io/{ip}/json"
        token = platform_config.IPINFO_API_KEY or "7911c021ce61ac"
        if token:
            url += f"?token={token}"

        try:
            raw = await self._execute_http_request(url)
            org_str = raw.get("org", "")
            if org_str:
                org_parts = org_str.split(" ", 1)
                asn = org_parts[0] if org_parts[0].startswith("AS") else "AS0"
                org_name = org_parts[1] if len(org_parts) > 1 else org_str
            else:
                asn = "Unknown"
                org_name = "Unknown Organization"

            profile = IPProfile(
                ip=ip,
                asn=asn,
                organization=org_name,
                country=raw.get("country", "Unknown"),
                city=raw.get("city", "Unknown"),
                hostname=raw.get("hostname", f"host-{ip.replace('.', '-')}.net"),
                source="IPinfo Live API"
            )
            await connector_cache.set_cached_item(cache_key, profile.model_dump(), getattr(platform_config, "CACHE_TTL_IPINFO", 86400))
            return profile
        except Exception as e:
            logger.warning(f"[IPINFO ERROR] Failed to fetch IP details for {ip}: {e}")
            return IPProfile(
                ip=ip,
                asn="Unknown",
                organization="Unknown Organization",
                country="Unknown",
                city="Unknown",
                hostname="Unknown",
                source="IPinfo Query Unreachable"
            )

ipinfo_provider = IPInfoProvider()
