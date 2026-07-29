from fastapi import APIRouter, Depends, Response, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api.deps import get_db
from app.models.investigation import Investigation
from app.schemas.report import MasterIntelligenceReport
from app.services.pdf_service import pdf_report_generator

router = APIRouter()

@router.get("/{id}", response_model=dict)
async def get_report_by_id(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/report/{id}
    Retrieves full investigation status and raw JSON report payload.
    """
    result = await db.execute(select(Investigation).where(Investigation.job_id == id))
    inv = result.scalars().first()
    if not inv or not inv.full_report_json:
        raise HTTPException(status_code=404, detail=f"Report with ID '{id}' was not found.")
    return inv.full_report_json

@router.get("/{id}/json")
async def download_report_json(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/report/{id}/json
    Downloads machine-readable JSON report file.
    """
    result = await db.execute(select(Investigation).where(Investigation.job_id == id))
    inv = result.scalars().first()
    if not inv or not inv.full_report_json:
        raise HTTPException(status_code=404, detail=f"Report with ID '{id}' was not found.")
    
    return Response(
        content=str(inv.full_report_json),
        media_type="application/json",
        headers={"Content-Disposition": f"attachment; filename=CyberShield_Report_{id}.json"}
    )

@router.get("/{id}/pdf")
async def download_report_pdf(id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/report/{id}/pdf
    Generates and downloads publication-ready PDF executive report.
    """
    result = await db.execute(select(Investigation).where(Investigation.job_id == id))
    inv = result.scalars().first()
    if not inv or not inv.full_report_json:
        raise HTTPException(status_code=404, detail=f"Report with ID '{id}' was not found.")

    report_obj = MasterIntelligenceReport(**inv.full_report_json)
    pdf_bytes = pdf_report_generator.generate_pdf(report_obj)

    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=CyberShield_Intelligence_Report_{id}.pdf"}
    )
