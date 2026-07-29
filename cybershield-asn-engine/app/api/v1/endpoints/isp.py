from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.api.deps import get_db
from app.services.isp_service import isp_service

router = APIRouter()

@router.get("/{name}", response_model=dict)
async def get_isp_profile(name: str, db: AsyncSession = Depends(get_db)):
    """
    GET /api/v1/isp/{name}
    Queries registered ISP intelligence profile and abuse/NOC contact card.
    """
    res = await isp_service.get_isp_profile(name, 15169 if "google" in name.lower() else 3356)
    return res.model_dump()
