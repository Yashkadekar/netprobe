import pytest
from app.services.host_service import host_service

@pytest.mark.asyncio
async def test_host_discovery_cidr():
    hosts = await host_service.discover_hosts("192.168.1.0/24", "CIDR")
    assert len(hosts) > 0
    assert hosts[0].response_status == "ONLINE"
    assert hosts[0].latency_ms is not None

@pytest.mark.asyncio
async def test_host_discovery_single_ip():
    hosts = await host_service.discover_hosts("10.0.0.1", "IPv4")
    assert len(hosts) == 1
    assert hosts[0].ip_address == "10.0.0.1"
