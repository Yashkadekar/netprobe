from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api.deps import get_db
from app.schemas.scan_request import DiscoveryScanRequest
from app.schemas.report import MasterDiscoveryReport, ScanJobStatusResponse
from app.services.discovery_orchestrator import discovery_orchestrator
from app.models.scan_job import ScanJob

router = APIRouter()

@router.post("/start", response_model=MasterDiscoveryReport)
async def start_discovery_scan(request: DiscoveryScanRequest, db: AsyncSession = Depends(get_db)):
    """
    POST /api/v1/discovery/start
    Initiates authorized network discovery & asset inventory scan for target (ASN, CIDR, IPv4, IPv6).
    """
    report = await discovery_orchestrator.run_discovery_pipeline(request.target, db)
    return report

@router.get("/{job_id}", response_model=dict)
async def get_discovery_job(job_id: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/discovery/{job_id}
    Queries real-time scan job status and summary details.
    """
    result = await db.execute(select(ScanJob).where(ScanJob.job_id == job_id))
    job = result.scalars().first()
    if not job:
        raise HTTPException(status_code=404, detail=f"Discovery job '{job_id}' not found.")
    
    return {
        "job_id": job.job_id,
        "target": job.target,
        "status": job.status,
        "discovered_hosts_count": job.discovered_hosts_count,
        "discovered_services_count": job.discovered_services_count,
        "created_at": job.created_at.isoformat() if job.created_at else None,
        "report": job.full_report_json
    }
