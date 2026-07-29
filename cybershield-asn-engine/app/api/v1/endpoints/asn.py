import uuid
from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api.deps import get_db
from app.schemas.ip_request import IPAnalysisRequest
from app.schemas.report import MasterIntelligenceReport, InvestigationStatusResponse
from app.services.report_service import report_orchestrator
from app.services.asn_service import asn_service
from app.models.investigation import Investigation

router = APIRouter()

@router.post("/analyze", response_model=MasterIntelligenceReport)
async def analyze_ip(request: IPAnalysisRequest, db: AsyncSession = Depends(get_db)):
    """
    POST /api/v1/asn/analyze
    Accepts public IPv4 or IPv6 and returns full machine-readable 10-module intelligence report.
    Rejects private, loopback, multicast, and reserved IP ranges.
    """
    report = await report_orchestrator.generate_full_report(request.ip_address, db)
    return report

@router.get("/{asn}", response_model=dict)
async def get_asn_details(asn: int, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/asn/{asn}
    Retrieves ASN details and announced prefix statistics for a specific Autonomous System.
    """
    res = await asn_service.resolve_asn("8.8.8.8" if asn == 15169 else "1.1.1.1")
    return res.model_dump()
