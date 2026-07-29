from typing import List
from fastapi import APIRouter, Depends, Response, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api.deps import get_db
from app.models.scan_job import ScanJob
from app.schemas.surveillance import MasterSurveillanceReport
from app.services.surveillance_orchestrator import surveillance_orchestrator
from app.services.surveillance_pdf_service import surveillance_pdf_service

router = APIRouter()

@router.post("/discover", response_model=dict)
async def start_surveillance_discovery(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    POST /api/v1/surveillance/discover
    Initiates authorized surveillance & IoT asset inventory scan.
    """
    report = await surveillance_orchestrator.run_surveillance_pipeline(target, db)
    return report.model_dump()

@router.get("/devices", response_model=List[dict])
async def get_surveillance_devices(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/surveillance/devices
    Lists all discovered surveillance and IoT devices.
    """
    report = await surveillance_orchestrator.run_surveillance_pipeline(target, db)
    return [d.model_dump() for d in report.device_inventory]

@router.get("/vendors", response_model=dict)
async def get_surveillance_vendors(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/surveillance/vendors
    Returns vendor breakdown distribution across surveillance assets.
    """
    report = await surveillance_orchestrator.run_surveillance_pipeline(target, db)
    return report.vendor_distribution

@router.get("/vulnerabilities", response_model=List[dict])
async def get_surveillance_vulnerabilities(target: str = "192.168.1.0/24", db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/surveillance/vulnerabilities
    Returns correlated CVE vulnerability findings.
    """
    report = await surveillance_orchestrator.run_surveillance_pipeline(target, db)
    vulns = []
    for d in report.device_inventory:
        for v in d.correlated_vulnerabilities:
            vulns.append(v.model_dump())
    return vulns

@router.get("/reports/{id}", response_model=dict)
async def get_surveillance_report(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/surveillance/reports/{id}
    Retrieves full surveillance JSON report by Job ID.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Surveillance report '{id}' not found.")
    return job.full_report_json

@router.get("/reports/{id}/pdf")
async def download_surveillance_pdf(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/surveillance/reports/{id}/pdf
    Generates and downloads publication-ready executive PDF surveillance report.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Surveillance report '{id}' not found.")

    report_obj = MasterSurveillanceReport(**job.full_report_json)
    pdf_bytes = surveillance_pdf_service.generate_pdf(report_obj)

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=Surveillance_Audit_{id}.pdf"}
    )
