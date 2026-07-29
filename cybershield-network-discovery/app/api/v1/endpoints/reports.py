import csv
import io
from fastapi import APIRouter, Depends, Response, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api.deps import get_db
from app.models.scan_job import ScanJob
from app.schemas.report import MasterDiscoveryReport
from app.services.pdf_service import pdf_report_generator

router = APIRouter()

@router.get("/{id}", response_model=dict)
async def get_report_by_id(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/reports/{id}
    Retrieves full discovery status and JSON report payload.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Discovery report '{id}' was not found.")
    return job.full_report_json

@router.get("/{id}/json")
async def download_report_json(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/reports/{id}/json
    Downloads raw machine-readable JSON asset report file.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Discovery report '{id}' was not found.")
    
    return Response(
        content=str(job.full_report_json),
        media_type="application/json",
        headers={"Content-Disposition": f"attachment; filename=CyberShield_Report_{id}.json"}
    )

@router.get("/{id}/pdf")
async def download_report_pdf(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/reports/{id}/pdf
    Generates and downloads publication-ready executive PDF report.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Discovery report '{id}' was not found.")

    report_obj = MasterDiscoveryReport(**job.full_report_json)
    pdf_bytes = pdf_report_generator.generate_pdf(report_obj)

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=CyberShield_Report_{id}.pdf"}
    )

@router.get("/{id}/csv")
async def download_report_csv(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/reports/{id}/csv
    Exports master asset inventory as a CSV spreadsheet.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == id))
    job = result.scalars().first()
    if not job or not job.full_report_json:
        raise HTTPException(status_code=404, detail=f"Discovery report '{id}' was not found.")

    report_obj = MasterDiscoveryReport(**job.full_report_json)
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Device ID", "IP Address", "Hostname", "Device Type", "OS", "Vendor", "Network"])
    
    for dev in report_obj.devices:
        writer.writerow([dev.device_id, dev.ip_address, dev.hostname or "", dev.device_type, dev.operating_system, dev.vendor, report_obj.target])

    return Response(
        content=output.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=CyberShield_Inventory_{id}.csv"}
    )
