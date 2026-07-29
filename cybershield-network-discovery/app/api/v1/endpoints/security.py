from fastapi import APIRouter
from app.services.host_service import host_service
from app.services.device_service import device_service
from app.services.port_service import port_service
from app.services.inventory_service import inventory_service
from app.services.security_infra_service import security_infra_service
from app.services.security_posture_service import security_posture_service

router = APIRouter()

@router.get("/posture", response_model=dict)
async def get_security_posture(target: str = "192.168.1.0/24"):
    """
    GET /api/v1/security/posture
    Evaluates AI exposure score, asset criticality index, and remediation actions.
    """
    hosts = await host_service.discover_hosts(target, "CIDR" if "/" in target else "IPv4")
    devices = await device_service.identify_devices(hosts)
    services = await port_service.discover_services(hosts)
    inventory = await inventory_service.build_inventory(devices, services)
    posture = await security_posture_service.evaluate_security_posture(target, inventory)
    return posture.model_dump()

@router.get("/infrastructure", response_model=dict)
async def get_security_infrastructure(target: str = "192.168.1.0/24"):
    """
    GET /api/v1/security/infrastructure
    Catalogs Firewalls, WAFs, IDS/IPS, Reverse Proxies, and Load Balancers.
    """
    hosts = await host_service.discover_hosts(target, "CIDR" if "/" in target else "IPv4")
    devices = await device_service.identify_devices(hosts)
    infra = await security_infra_service.identify_security_controls(devices)
    return infra.model_dump()
