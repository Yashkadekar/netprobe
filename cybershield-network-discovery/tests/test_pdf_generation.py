import pytest
from app.services.pdf_service import pdf_report_generator
from app.services.discovery_orchestrator import discovery_orchestrator
from app.core.database import AsyncSessionLocal

@pytest.mark.asyncio
async def test_pdf_rendering():
    async with AsyncSessionLocal() as session:
        report = await discovery_orchestrator.run_discovery_pipeline("192.168.1.0/24", session)

    pdf_bytes = pdf_report_generator.generate_pdf(report)
    assert pdf_bytes is not None
    assert len(pdf_bytes) > 1000
    assert pdf_bytes.startswith(b"%PDF")
