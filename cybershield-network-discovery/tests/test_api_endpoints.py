import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_health_endpoint(async_client: AsyncClient):
    response = await async_client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

@pytest.mark.asyncio
async def test_discovery_start_endpoint(async_client: AsyncClient):
    response = await async_client.post("/api/v1/discovery/start", json={"target": "192.168.1.0/24"})
    assert response.status_code == 200
    data = response.json()
    assert "job_id" in data
    assert data["target"] == "192.168.1.0/24"
    assert len(data["hosts"]) > 0
    assert len(data["devices"]) > 0

@pytest.mark.asyncio
async def test_report_pdf_download(async_client: AsyncClient):
    res_scan = await async_client.post("/api/v1/discovery/start", json={"target": "10.0.0.1"})
    assert res_scan.status_code == 200
    job_id = res_scan.json()["job_id"]

    res_pdf = await async_client.get(f"/api/v1/reports/{job_id}/pdf")
    assert res_pdf.status_code == 200
    assert res_pdf.headers["content-type"] == "application/pdf"
    assert res_pdf.content.startswith(b"%PDF")
