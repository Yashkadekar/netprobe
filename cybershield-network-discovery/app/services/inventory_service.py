from typing import List
from datetime import datetime, timezone
from app.schemas.device import DeviceFingerprint
from app.schemas.service import ExposedService
from app.schemas.inventory import AssetInventoryItem

class AssetInventoryService:
    async def build_inventory(self, devices: List[DeviceFingerprint], services: List[ExposedService]) -> List[AssetInventoryItem]:
        inventory = []
        now_str = datetime.now(timezone.utc).isoformat()

        for d in devices:
            dev_services = [s for s in services if s.ip_address == d.ip_address]
            net_range = f"{d.ip_address.rsplit('.', 1)[0]}.0/24" if "." in d.ip_address else "IPv6 Subnet"

            item = AssetInventoryItem(
                device_id=d.device_id,
                ip_address=d.ip_address,
                hostname=d.hostname,
                device_type=d.device_type,
                operating_system=d.operating_system,
                vendor=d.vendor,
                network=net_range,
                services=dev_services,
                discovery_time=now_str,
                last_updated=now_str
            )
            inventory.append(item)

        return inventory

inventory_service = AssetInventoryService()
