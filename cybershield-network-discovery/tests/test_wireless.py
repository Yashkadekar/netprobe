import pytest
from httpx import AsyncClient
from app.services.wireless_orchestrator import wireless_orchestrator
from app.services.wireless_pdf_service import wireless_pdf_service
from app.core.database import AsyncSessionLocal

@pytest.mark.asyncio
async def test_wireless_pipeline():
    async with AsyncSessionLocal() as session:
        report = await wireless_orchestrator.run_wireless_pipeline("192.168.1.0/24", session)

    assert report.total_access_points > 0
    assert report.total_connected_clients > 0
    assert len(report.access_points) > 0
    assert "802.1X" in report.authentication_assessment.protocols_in_use[0] or "WPA3" in report.authentication_assessment.protocols_in_use[0]

@pytest.mark.asyncio
async def test_wireless_pdf_generation():
    async with AsyncSessionLocal() as session:
        report = await wireless_orchestrator.run_wireless_pipeline("192.168.1.0/24", session)

    pdf_bytes = wireless_pdf_service.generate_pdf(report)
    assert pdf_bytes is not None
    assert len(pdf_bytes) > 1000
    assert pdf_bytes.startswith(b"%PDF")

@pytest.mark.asyncio
async def test_wireless_endpoints(async_client: AsyncClient):
    res_disc = await async_client.post("/api/v1/wireless/discover", json={"target": "192.168.1.0/24"})
    assert res_disc.status_code == 200
    job_id = res_disc.json()["job_id"]

    res_aps = await async_client.get("/api/v1/wireless/access-points")
    assert res_aps.status_code == 200
    assert len(res_aps.json()) > 0

    res_clients = await async_client.get("/api/v1/wireless/clients")
    assert res_clients.status_code == 200

    res_risk = await async_client.get("/api/v1/wireless/risk")
    assert res_risk.status_code == 200
    assert res_risk.json()["composite_risk_score"] > 0

    res_pdf = await async_client.get(f"/api/v1/wireless/reports/{job_id}/pdf")
    assert res_pdf.status_code == 200
    assert res_pdf.headers["content-type"] == "application/pdf"
