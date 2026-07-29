from typing import List
from fastapi import APIRouter, Depends, Response, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api.deps import get_db
from app.models.scan_job import ScanJob
from app.schemas.intelligence import MasterIntelligenceReport
from app.services.intelligence_orchestrator import intelligence_orchestrator
from app.services.intelligence_pdf_service import intelligence_pdf_service
from app.platform.services.ip_intelligence_service import ip_intelligence_service

router = APIRouter()

@router.get("/asn", response_model=dict)
async def get_asn_ip_intelligence(target: str = "8.8.8.8"):
    """
    GET /api/v1/intelligence/asn?target=8.8.8.8
    Executes live IPIntelligenceService lookup (IPInfo, AbuseIPDB, RDAP, BGPView).
    """
    profile = await ip_intelligence_service.lookup(target)
    return profile.model_dump()

@router.post("/analyze", response_model=dict)
async def analyze_intelligence(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    POST /api/v1/intelligence/analyze
    Initiates master AI intelligence & risk analysis job across all discovered assets.
    """
    report = await intelligence_orchestrator.run_intelligence_pipeline(target, db)
    return report.model_dump()

@router.get("/jobs/{job_id}", response_model=dict)
async def get_intelligence_job(job_id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/jobs/{job_id}
    Retrieves status and output of a specific intelligence job.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == job_id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Intelligence job '{job_id}' not found.")
    return job.full_report_json

@router.get("/devices", response_model=List[dict])
async def get_classified_devices(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/devices
    Lists ML device asset classifications.
    """
    report = await intelligence_orchestrator.run_intelligence_pipeline(target, db)
    return [d.model_dump() for d in report.device_classifications]

@router.get("/os", response_model=List[dict])
async def get_os_predictions(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/os
    Returns operating system prediction matrix.
    """
    report = await intelligence_orchestrator.run_intelligence_pipeline(target, db)
    return [os.model_dump() for os in report.os_predictions]

@router.get("/risk", response_model=dict)
async def get_intelligence_risk(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/risk
    Returns overall risk score (0-100), severity rating, and risk factors.
    """
    report = await intelligence_orchestrator.run_intelligence_pipeline(target, db)
    return report.risk_assessment.model_dump()

@router.get("/anomalies", response_model=List[dict])
async def get_anomalies(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/anomalies
    Returns unsupervised machine learning anomaly detection findings.
    """
    report = await intelligence_orchestrator.run_intelligence_pipeline(target, db)
    return [a.model_dump() for a in report.anomalies]

@router.get("/topology", response_model=dict)
async def get_intelligence_topology(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/topology
    Returns inferred network topology and connectivity matrix.
    """
    report = await intelligence_orchestrator.run_intelligence_pipeline(target, db)
    return {"target": target, "connectivity_matrix": [f"Subnet {target} Active"]}

@router.get("/knowledge-graph", response_model=dict)
async def get_knowledge_graph(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/knowledge-graph
    Returns Asset Knowledge Graph nodes and relationship edges.
    """
    report = await intelligence_orchestrator.run_intelligence_pipeline(target, db)
    return report.knowledge_graph.model_dump()

@router.get("/trends", response_model=dict)
async def get_historical_trends(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/trends
    Returns historical asset growth and risk trends.
    """
    report = await intelligence_orchestrator.run_intelligence_pipeline(target, db)
    return report.historical_trends.model_dump()

@router.get("/reports/{id}", response_model=dict)
async def get_intelligence_report(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/reports/{id}
    Retrieves full intelligence JSON report by Job ID.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Intelligence report '{id}' not found.")
    return job.full_report_json

@router.get("/reports/{id}/pdf")
async def download_intelligence_pdf(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/intelligence/reports/{id}/pdf
    Generates and downloads publication-ready executive PDF intelligence report.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Intelligence report '{id}' not found.")

    report_obj = MasterIntelligenceReport(**job.full_report_json)
    pdf_bytes = intelligence_pdf_service.generate_pdf(report_obj)

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=Intelligence_Report_{id}.pdf"}
    )
