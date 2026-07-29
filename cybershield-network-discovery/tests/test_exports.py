import pytest
from httpx import AsyncClient
from app.services.subnet_service import subnet_service
from app.services.host_service import host_service
from app.services.device_service import device_service
from app.services.topology_service import topology_service

@pytest.mark.asyncio
async def test_mermaid_export():
    subnets = await subnet_service.discover_subnets(["192.168.1.0/24"])
    hosts = await host_service.discover_hosts("192.168.1.0/24", "CIDR")
    devices = await device_service.identify_devices(hosts)

    mermaid_str = topology_service.generate_mermaid_diagram("192.168.1.0/24", subnets, devices)
    assert mermaid_str.startswith("flowchart TD")
    assert "-->" in mermaid_str

@pytest.mark.asyncio
async def test_graphml_export():
    subnets = await subnet_service.discover_subnets(["192.168.1.0/24"])
    hosts = await host_service.discover_hosts("192.168.1.0/24", "CIDR")
    devices = await device_service.identify_devices(hosts)

    graphml_xml = topology_service.generate_graphml_xml("192.168.1.0/24", subnets, devices)
    assert "<graphml" in graphml_xml
    assert "<node" in graphml_xml
    assert "<edge" in graphml_xml

@pytest.mark.asyncio
async def test_csv_export_endpoint(async_client: AsyncClient):
    res_scan = await async_client.post("/api/v1/discovery/start", json={"target": "192.168.1.0/24"})
    assert res_scan.status_code == 200
    job_id = res_scan.json()["job_id"]

    res_csv = await async_client.get(f"/api/v1/reports/{job_id}/csv")
    assert res_csv.status_code == 200
    assert "text/csv" in res_csv.headers["content-type"]
    assert "Device ID,IP Address" in res_csv.text
