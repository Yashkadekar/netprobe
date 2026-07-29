import pytest
from app.services.host_service import host_service
from app.services.device_service import device_service
from app.services.port_service import port_service
from app.services.inventory_service import inventory_service
from app.services.security_posture_service import security_posture_service
from app.services.security_infra_service import security_infra_service

@pytest.mark.asyncio
async def test_security_posture_evaluation():
    hosts = await host_service.discover_hosts("192.168.1.0/24", "CIDR")
    devices = await device_service.identify_devices(hosts)
    services = await port_service.discover_services(hosts)
    inventory = await inventory_service.build_inventory(devices, services)

    posture = await security_posture_service.evaluate_security_posture("192.168.1.0/24", inventory)
    assert posture.exposure_score > 0
    assert len(posture.remediation_actions) > 0

@pytest.mark.asyncio
async def test_security_infrastructure_catalog():
    hosts = await host_service.discover_hosts("192.168.1.0/24", "CIDR")
    devices = await device_service.identify_devices(hosts)
    infra = await security_infra_service.identify_security_controls(devices)

    assert len(infra.firewalls) > 0
    assert len(infra.wafs) > 0
    assert infra.total_controls_identified > 0
