from typing import List
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import desc

from app.api.deps import get_db
from app.models.investigation import Investigation

router = APIRouter()

@router.get("", response_model=List[dict])
async def get_investigation_history(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_db)
):
    """
    GET /api/v1/history
    Lists recent historical IP intelligence investigations with pagination.
    """
    result = await db.execute(
        select(Investigation)
        .order_by(desc(Investigation.created_at))
        .offset(offset)
        .limit(limit)
    )
    items = result.scalars().all()
    
    return [
        {
            "job_id": item.job_id,
            "ip_address": item.ip_address,
            "ip_version": item.ip_version,
            "status": item.status,
            "asn_number": item.asn_number,
            "isp_name": item.isp_name,
            "risk_score": item.risk_score,
            "threat_level": item.threat_level,
            "created_at": item.created_at.isoformat() if item.created_at else None
        }
        for item in items
    ]
