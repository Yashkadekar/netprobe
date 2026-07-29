from typing import List
from fastapi import APIRouter, Depends, Response, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api.deps import get_db
from app.models.scan_job import ScanJob
from app.schemas.wireless import MasterWirelessReport
from app.services.wireless_orchestrator import wireless_orchestrator
from app.services.wireless_pdf_service import wireless_pdf_service

router = APIRouter()

@router.post("/discover", response_model=dict)
async def start_wireless_discovery(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    POST /api/v1/wireless/discover
    Initiates authorized wireless infrastructure & security assessment scan.
    """
    report = await wireless_orchestrator.run_wireless_pipeline(target, db)
    return report.model_dump()

@router.get("/networks", response_model=List[dict])
async def get_wireless_networks(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/wireless/networks
    Lists discovered SSIDs, BSSIDs, channels, and encryption methods.
    """
    report = await wireless_orchestrator.run_wireless_pipeline(target, db)
    return [n.model_dump() for n in report.wireless_networks]

@router.get("/access-points", response_model=List[dict])
async def get_access_points(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/wireless/access-points
    Lists all discovered Access Points (Cisco Meraki, Aruba, Ubiquiti, etc.).
    """
    report = await wireless_orchestrator.run_wireless_pipeline(target, db)
    return [ap.model_dump() for ap in report.access_points]

@router.get("/access-points/{id}", response_model=dict)
async def get_access_point_by_id(id: str, target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/wireless/access-points/{id}
    Retrieves detailed profile for a specific Access Point.
    """
    report = await wireless_orchestrator.run_wireless_pipeline(target, db)
    for ap in report.access_points:
        if ap.ap_id.lower() == id.lower():
            return ap.model_dump()
    raise HTTPException(status_code=404, detail=f"Access Point '{id}' not found.")

@router.get("/clients", response_model=List[dict])
async def get_wireless_clients(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/wireless/clients
    Returns connected wireless client inventory and AP associations.
    """
    report = await wireless_orchestrator.run_wireless_pipeline(target, db)
    return [c.model_dump() for c in report.client_inventory]

@router.get("/controllers", response_model=List[dict])
async def get_wireless_controllers(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/wireless/controllers
    Lists Wireless LAN Controllers (WLCs).
    """
    report = await wireless_orchestrator.run_wireless_pipeline(target, db)
    return [ctl.model_dump() for ctl in report.controllers]

@router.get("/risk", response_model=dict)
async def get_wireless_risk(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/wireless/risk
    Retrieves composite wireless risk assessment score and posture grade.
    """
    report = await wireless_orchestrator.run_wireless_pipeline(target, db)
    return {
        "target": target,
        "composite_risk_score": report.composite_risk_score,
        "wireless_posture_grade": report.wireless_posture_grade,
        "prioritized_remediation_actions": report.prioritized_remediation_actions
    }

@router.get("/reports/{id}", response_model=dict)
async def get_wireless_report(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/wireless/reports/{id}
    Retrieves full wireless JSON report by Job ID.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Wireless report '{id}' not found.")
    return job.full_report_json

@router.get("/reports/{id}/pdf")
async def download_wireless_pdf(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/wireless/reports/{id}/pdf
    Generates and downloads publication-ready executive PDF wireless report.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Wireless report '{id}' not found.")

    report_obj = MasterWirelessReport(**job.full_report_json)
    pdf_bytes = wireless_pdf_service.generate_pdf(report_obj)

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=Wireless_Audit_{id}.pdf"}
    )
