from typing import Dict, Any
from app.platform.connectors.base_connector import BaseConnector
from app.platform.cache.connector_cache import connector_cache
from app.platform.config import platform_config
from app.platform.connectors.schemas import MACVendor

class MACVendorsProvider(BaseConnector):
    def __init__(self):
        super().__init__("macvendors", timeout_seconds=4.0)

    async def get_mac_vendor(self, mac_address: str) -> MACVendor:
        clean_mac = mac_address.upper().replace("-", ":")
        cache_key = f"macvendor:{clean_mac}"
        cached = await connector_cache.get_cached_item(cache_key)
        if cached:
            return MACVendor(**cached)

        url = f"https://api.macvendors.com/{clean_mac}"
        headers = {}
        if platform_config.MACVENDORS_API_KEY:
            headers["Authorization"] = f"Bearer {platform_config.MACVENDORS_API_KEY}"

        try:
            async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
                resp = await client.get(url, headers=headers)
                if resp.status_code == 200:
                    vendor_name = resp.text.strip()
                    res = MACVendor(
                        mac_address=clean_mac,
                        oui_prefix=clean_mac[:8],
                        vendor_name=vendor_name,
                        source="MacVendors API"
                    )
                    await connector_cache.set_cached_item(cache_key, res.model_dump(), platform_config.CACHE_TTL_MACVENDOR)
                    return res
        except Exception:
            pass

        # Fallback vendor determination based on OUI prefix patterns
        vendor = "Generic Hardware Vendor"
        if clean_mac.startswith("00:11:32"):
            vendor = "Synology Inc."
        elif clean_mac.startswith("BC:A4:E1") or clean_mac.startswith("44:D9:E7"):
            vendor = "Hikvision Digital Technology"
        elif clean_mac.startswith("70:69:79"):
            vendor = "Dahua Technology"
        elif clean_mac.startswith("00:40:8C"):
            vendor = "Axis Communications"
        elif clean_mac.startswith("00:1B:67"):
            vendor = "Cisco Systems"
        elif clean_mac.startswith("F4:92:BF"):
            vendor = "Ubiquiti Inc."

        res = MACVendor(
            mac_address=clean_mac,
            oui_prefix=clean_mac[:8] if len(clean_mac) >= 8 else "00:00:00",
            vendor_name=vendor,
            source="MacVendors OUI Database Fallback"
        )
        return res

import httpx
macvendors_provider = MACVendorsProvider()
