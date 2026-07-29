import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_health_endpoint(async_client: AsyncClient):
    response = await async_client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

@pytest.mark.asyncio
async def test_analyze_valid_ip(async_client: AsyncClient):
    response = await async_client.post("/api/v1/asn/analyze", json={"ip_address": "8.8.8.8"})
    assert response.status_code == 200
    data = response.json()
    assert "job_id" in data
    assert data["input_ip"] == "8.8.8.8"
    assert data["asn_details"]["asn_number"] == 15169
    assert data["ai_risk_analysis"]["isp_risk_score"] < 30

@pytest.mark.asyncio
async def test_analyze_reject_private_ip(async_client: AsyncClient):
    response = await async_client.post("/api/v1/asn/analyze", json={"ip_address": "192.168.1.1"})
    assert response.status_code == 400
    data = response.json()
    assert data["detail"]["code"] == "REJECTED_PRIVATE_IP"

@pytest.mark.asyncio
async def test_report_pdf_download(async_client: AsyncClient):
    # 1. Trigger analysis
    res_analyze = await async_client.post("/api/v1/asn/analyze", json={"ip_address": "1.1.1.1"})
    assert res_analyze.status_code == 200
    job_id = res_analyze.json()["job_id"]

    # 2. Download PDF
    res_pdf = await async_client.get(f"/api/v1/report/{job_id}/pdf")
    assert res_pdf.status_code == 200
    assert res_pdf.headers["content-type"] == "application/pdf"
    assert res_pdf.content.startswith(b"%PDF")
