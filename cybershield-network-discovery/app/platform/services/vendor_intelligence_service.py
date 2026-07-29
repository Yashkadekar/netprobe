from app.platform.connectors.schemas import MACVendor
from app.platform.providers.macvendors_provider import macvendors_provider

class VendorIntelligenceService:
    async def lookup_mac(self, mac: str) -> MACVendor:
        return await macvendors_provider.get_mac_vendor(mac)

vendor_intelligence_service = VendorIntelligenceService()
