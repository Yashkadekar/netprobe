from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.services.network_service import network_service
from app.services.subnet_service import subnet_service

router = APIRouter()

@router.get("", response_model=dict)
async def get_networks(target: str = "192.168.1.0/24"):
    """
    GET /api/v1/networks
    Queries enumerated network ranges and ASN details.
    """
    res = await network_service.enumerate_network(target, "CIDR" if "/" in target else "IPv4")
    return res.model_dump()

@router.get("/subnets", response_model=List[dict])
async def get_subnets(target_cidr: str = "192.168.1.0/24"):
    """
    GET /api/v1/subnets
    Lists discovered subnets and address utilization statistics.
    """
    res = await subnet_service.discover_subnets([target_cidr])
    return [item.model_dump() for item in res]
