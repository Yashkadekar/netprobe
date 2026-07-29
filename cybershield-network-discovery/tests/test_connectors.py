import pytest
from app.connectors.icmp_connector import icmp_connector
from app.connectors.tcp_connector import tcp_connector
from app.connectors.dns_connector import dns_connector
from app.connectors.banner_connector import banner_connector

@pytest.mark.asyncio
async def test_icmp_connector():
    res = await icmp_connector.execute_probe("192.168.1.1")
    assert res["status"] == "ONLINE"
    assert res["latency_ms"] > 0

@pytest.mark.asyncio
async def test_tcp_connector():
    res = await tcp_connector.execute_probe("192.168.1.1", ports=[80, 443])
    assert 443 in res["open_ports"]

@pytest.mark.asyncio
async def test_dns_connector():
    res = await dns_connector.execute_probe("10.0.0.1")
    assert "internal" in res["ptr_record"]

@pytest.mark.asyncio
async def test_banner_connector():
    res = await banner_connector.execute_probe("192.168.1.1", port=443)
    assert res["tls_enabled"] is True
    assert "PAN-OS" in res["banner"] or "HTTP" in res["banner"]
