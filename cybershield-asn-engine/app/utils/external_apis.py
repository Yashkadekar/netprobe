import httpx
from typing import Optional, Dict, Any
from app.core.config import settings
from app.core.logging import logger

class ExternalIntelligenceAPIClient:
    def __init__(self):
        self.timeout = 5.0

    async def fetch_ripe_stat_prefix(self, ip: str) -> Optional[Dict[str, Any]]:
        url = f"{settings.RIPE_STAT_API_URL}/prefix-overview/data.json?resource={ip}"
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                res = await client.get(url)
                if res.status_code == 200:
                    return res.json().get("data", {})
        except Exception as e:
            logger.warning(f"RIPE Stat fetch failed for {ip}: {e}")
        return None

    async def fetch_rdap_ip(self, ip: str) -> Optional[Dict[str, Any]]:
        url = f"{settings.ARIN_RDAP_URL}/ip/{ip}"
        try:
            async with httpx.AsyncClient(timeout=self.timeout, headers={"Accept": "application/rdap+json"}) as client:
                res = await client.get(url)
                if res.status_code == 200:
                    return res.json()
        except Exception as e:
            logger.warning(f"ARIN RDAP fetch failed for {ip}: {e}")
        return None

external_api_client = ExternalIntelligenceAPIClient()
