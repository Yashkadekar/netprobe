import pytest
from httpx import AsyncClient
from app.services.intelligence_orchestrator import intelligence_orchestrator
from app.services.intelligence_pdf_service import intelligence_pdf_service
from app.core.database import AsyncSessionLocal

@pytest.mark.asyncio
async def test_intelligence_pipeline():
    async with AsyncSessionLocal() as session:
        report = await intelligence_orchestrator.run_intelligence_pipeline("192.168.1.0/24", session)

    assert len(report.device_classifications) > 0
    assert len(report.os_predictions) > 0
    assert report.risk_assessment.overall_risk_score > 0
    assert len(report.knowledge_graph.nodes) > 0
    assert "Executive Summary" in report.llm_summaries.executive_summary

@pytest.mark.asyncio
async def test_intelligence_pdf_generation():
    async with AsyncSessionLocal() as session:
        report = await intelligence_orchestrator.run_intelligence_pipeline("192.168.1.0/24", session)

    pdf_bytes = intelligence_pdf_service.generate_pdf(report)
    assert pdf_bytes is not None
    assert len(pdf_bytes) > 1000
    assert pdf_bytes.startswith(b"%PDF")

@pytest.mark.asyncio
async def test_intelligence_endpoints(async_client: AsyncClient):
    res_disc = await async_client.post("/api/v1/intelligence/analyze", json={"target": "192.168.1.0/24"})
    assert res_disc.status_code == 200
    job_id = res_disc.json()["job_id"]

    res_devs = await async_client.get("/api/v1/intelligence/devices")
    assert res_devs.status_code == 200
    assert len(res_devs.json()) > 0

    res_os = await async_client.get("/api/v1/intelligence/os")
    assert res_os.status_code == 200

    res_risk = await async_client.get("/api/v1/intelligence/risk")
    assert res_risk.status_code == 200
    assert res_risk.json()["overall_risk_score"] > 0

    res_anom = await async_client.get("/api/v1/intelligence/anomalies")
    assert res_anom.status_code == 200

    res_kg = await async_client.get("/api/v1/intelligence/knowledge-graph")
    assert res_kg.status_code == 200
    assert "nodes" in res_kg.json()

    res_pdf = await async_client.get(f"/api/v1/intelligence/reports/{job_id}/pdf")
    assert res_pdf.status_code == 200
    assert res_pdf.headers["content-type"] == "application/pdf"
