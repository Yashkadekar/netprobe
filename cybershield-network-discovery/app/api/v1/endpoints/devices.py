from typing import List
from fastapi import APIRouter
from app.services.host_service import host_service
from app.services.device_service import device_service

router = APIRouter()

@router.get("", response_model=List[dict])
async def get_devices(target: str = "192.168.1.0/24"):
    """
    GET /api/v1/devices
    Queries fingerprinted device inventory including OS, vendor, and platform details.
    """
    hosts = await host_service.discover_hosts(target, "CIDR" if "/" in target else "IPv4")
    devices = await device_service.identify_devices(hosts)
    return [d.model_dump() for d in devices]
