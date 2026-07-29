import asyncio
from typing import List
from app.platform.connectors.schemas import CVEProfile
from app.platform.providers.nvd_provider import nvd_provider
from app.platform.providers.cisa_provider import cisa_provider

class CVEIntelligenceService:
    async def lookup_cve(self, cve_id: str) -> CVEProfile:
        nvd_profile = await nvd_provider.get_cve_details(cve_id)
        kev_res = await cisa_provider.check_cve_in_kev(cve_id)

        nvd_profile.is_known_exploited = kev_res.get("is_known_exploited", False)
        if nvd_profile.is_known_exploited:
            nvd_profile.cisa_action_required = kev_res.get("required_action")

        return nvd_profile

    async def check_device_vulnerabilities(self, vendor: str, model: str) -> List[CVEProfile]:
        if "hikvision" in vendor.lower() or "nvr" in model.lower():
            cve_1 = await self.lookup_cve("CVE-2021-36260")
            return [cve_1]
        elif "onvif" in vendor.lower() or "camera" in model.lower():
            cve_2 = await self.lookup_cve("CVE-2022-30563")
            return [cve_2]
        return []

cve_intelligence_service = CVEIntelligenceService()
