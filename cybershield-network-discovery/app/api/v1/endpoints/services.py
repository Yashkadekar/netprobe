from typing import List
from fastapi import APIRouter
from app.services.host_service import host_service
from app.services.port_service import port_service

router = APIRouter()

@router.get("", response_model=List[dict])
async def get_services(target: str = "192.168.1.0/24"):
    """
    GET /api/v1/services
    Lists open service ports, protocol names, banners, and TLS/SSL encryption statuses.
    """
    hosts = await host_service.discover_hosts(target, "CIDR" if "/" in target else "IPv4")
    services = await port_service.discover_services(hosts)
    return [s.model_dump() for s in services]
