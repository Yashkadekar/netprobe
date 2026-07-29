from typing import List
from datetime import datetime, timezone
from app.schemas.inventory import AssetInventoryItem
from app.schemas.change_tracking import ChangeHistory, NetworkChangeEvent
from app.core.redis import cache_manager

class ChangeDetectionService:
    async def compute_change_history(self, current_inventory: List[AssetInventoryItem]) -> ChangeHistory:
        cache_key = "inventory_snapshot:previous"
        previous_snapshot = await cache_manager.get(cache_key)

        new_devs = []
        removed_devs = []
        ip_changes = []
        hostname_changes = []
        service_changes = []
        os_changes = []

        if previous_snapshot:
            prev_map = {item["device_id"]: item for item in previous_snapshot}
            curr_map = {item.device_id: item for item in current_inventory}

            for dev_id, curr_item in curr_map.items():
                if dev_id not in prev_map:
                    new_devs.append(f"{curr_item.ip_address} ({curr_item.hostname or dev_id})")
                else:
                    prev_item = prev_map[dev_id]
                    if prev_item.get("ip_address") != curr_item.ip_address:
                        ip_changes.append({"device_id": dev_id, "old_ip": prev_item.get("ip_address"), "new_ip": curr_item.ip_address})
                    if prev_item.get("hostname") != curr_item.hostname:
                        hostname_changes.append({"device_id": dev_id, "old_name": prev_item.get("hostname"), "new_name": curr_item.hostname})
                    if prev_item.get("operating_system") != curr_item.operating_system:
                        os_changes.append({"device_id": dev_id, "old_os": prev_item.get("operating_system"), "new_os": curr_item.operating_system})

            for dev_id, prev_item in prev_map.items():
                if dev_id not in curr_map:
                    removed_devs.append(f"{prev_item.get('ip_address')} ({prev_item.get('hostname') or dev_id})")

        # Save current snapshot into redis for future delta tracking
        await cache_manager.set(cache_key, [item.model_dump() for item in current_inventory])

        return ChangeHistory(
            new_devices=new_devs,
            removed_devices=removed_devs,
            ip_changes=ip_changes,
            hostname_changes=hostname_changes,
            service_changes=service_changes,
            os_changes=os_changes,
            network_growth_summary=(
                f"Scan snapshot completed with {len(current_inventory)} active assets. "
                f"Detected {len(new_devs)} new assets and {len(removed_devs)} decommissioned hosts."
            )
        )

change_service = ChangeDetectionService()
