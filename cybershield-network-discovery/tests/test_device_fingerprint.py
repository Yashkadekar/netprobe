import pytest
from app.schemas.host import DiscoveredHost
from app.services.device_service import device_service

@pytest.mark.asyncio
async def test_device_identification():
    mock_host = DiscoveredHost(
        ip_address="192.168.1.1",
        response_status="ONLINE",
        latency_ms=1.2,
        hostname="gw-core.corp.local",
        discovery_method="ARP",
        first_seen="2026-01-01T00:00:00Z",
        last_seen="2026-01-01T00:00:00Z"
    )

    devices = await device_service.identify_devices([mock_host])
    assert len(devices) == 1
    assert devices[0].device_type == "Firewall / Router"
    assert "Palo Alto" in devices[0].operating_system
    assert devices[0].confidence_score > 0.8
