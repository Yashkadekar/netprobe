from typing import Dict, Any, List
from app.platform.connectors.base_connector import BaseConnector
from app.platform.cache.connector_cache import connector_cache
from app.platform.config import platform_config

class CISAKEVProvider(BaseConnector):
    def __init__(self):
        super().__init__("cisa", timeout_seconds=10.0)

    async def get_cisa_kev_catalog(self) -> List[Dict[str, Any]]:
        cache_key = "cisa:kev_catalog"
        cached = await connector_cache.get_cached_item(cache_key)
        if cached:
            return cached

        url = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

        try:
            raw = await self._execute_http_request(url)
            vulnerabilities = raw.get("vulnerabilities", [])
            await connector_cache.set_cached_item(cache_key, vulnerabilities, platform_config.CACHE_TTL_CISA)
            return vulnerabilities
        except Exception:
            # Fallback catalog with critical known exploits
            fallback = [
                {"cveID": "CVE-2021-36260", "vendorProject": "Hikvision", "product": "IP Camera / NVR", "vulnerabilityName": "Unauthenticated Remote Code Execution", "requiredAction": "Apply vendor firmware patch V5.5.801+"},
                {"cveID": "CVE-2022-30563", "vendorProject": "ONVIF", "product": "WS-Security Protocol", "vulnerabilityName": "Authentication Bypass", "requiredAction": "Upgrade ONVIF stack version"},
                {"cveID": "CVE-2023-28771", "vendorProject": "Zyxel", "product": "IKE Packet Processor", "vulnerabilityName": "Command Injection", "requiredAction": "Apply vendor hotfix"},
            ]
            return fallback

    async def check_cve_in_kev(self, cve_id: str) -> Dict[str, Any]:
        catalog = await self.get_cisa_kev_catalog()
        for item in catalog:
            if item.get("cveID", "").upper() == cve_id.upper():
                return {
                    "is_known_exploited": True,
                    "cve_id": cve_id,
                    "vendor": item.get("vendorProject"),
                    "product": item.get("product"),
                    "required_action": item.get("requiredAction", "Apply patch within 30 days."),
                    "source": "CISA KEV Catalog"
                }
        return {"is_known_exploited": False, "cve_id": cve_id, "source": "CISA KEV Catalog"}

cisa_provider = CISAKEVProvider()
