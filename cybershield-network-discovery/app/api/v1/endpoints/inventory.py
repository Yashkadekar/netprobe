from fastapi import APIRouter
from app.services.host_service import host_service
from app.services.device_service import device_service
from app.services.port_service import port_service
from app.services.inventory_service import inventory_service
from app.services.change_service import change_service

router = APIRouter()

@router.get("/changes", response_model=dict)
async def get_inventory_changes(target: str = "192.168.1.0/24"):
    """
    GET /api/v1/inventory/changes
    Queries change detection log (new devices, decommissioned hosts, IP drifts).
    """
    hosts = await host_service.discover_hosts(target, "CIDR" if "/" in target else "IPv4")
    devices = await device_service.identify_devices(hosts)
    services = await port_service.discover_services(hosts)
    inventory = await inventory_service.build_inventory(devices, services)
    changes = await change_service.compute_change_history(inventory)
    return changes.model_dump()
