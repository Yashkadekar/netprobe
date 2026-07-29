import pytest
from httpx import AsyncClient
from app.services.surveillance_orchestrator import surveillance_orchestrator
from app.services.surveillance_pdf_service import surveillance_pdf_service
from app.core.database import AsyncSessionLocal

@pytest.mark.asyncio
async def test_surveillance_pipeline():
    async with AsyncSessionLocal() as session:
        report = await surveillance_orchestrator.run_surveillance_pipeline("192.168.1.0/24", session)

    assert report.total_surveillance_devices > 0
    assert len(report.device_inventory) > 0
    assert "Hikvision" in report.vendor_distribution or "Dahua Technology" in report.vendor_distribution

@pytest.mark.asyncio
async def test_surveillance_pdf_generation():
    async with AsyncSessionLocal() as session:
        report = await surveillance_orchestrator.run_surveillance_pipeline("192.168.1.0/24", session)

    pdf_bytes = surveillance_pdf_service.generate_pdf(report)
    assert pdf_bytes is not None
    assert len(pdf_bytes) > 1000
    assert pdf_bytes.startswith(b"%PDF")

@pytest.mark.asyncio
async def test_surveillance_endpoints(async_client: AsyncClient):
    res_disc = await async_client.post("/api/v1/surveillance/discover", json={"target": "192.168.1.0/24"})
    assert res_disc.status_code == 200
    job_id = res_disc.json()["job_id"]

    res_devs = await async_client.get("/api/v1/surveillance/devices")
    assert res_devs.status_code == 200
    assert len(res_devs.json()) > 0

    res_vendors = await async_client.get("/api/v1/surveillance/vendors")
    assert res_vendors.status_code == 200

    res_vulns = await async_client.get("/api/v1/surveillance/vulnerabilities")
    assert res_vulns.status_code == 200

    res_pdf = await async_client.get(f"/api/v1/surveillance/reports/{job_id}/pdf")
    assert res_pdf.status_code == 200
    assert res_pdf.headers["content-type"] == "application/pdf"
