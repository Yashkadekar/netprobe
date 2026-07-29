from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db
from app.services.host_service import host_service

router = APIRouter()

@router.get("", response_model=List[dict])
async def get_hosts(target: str = "192.168.1.0/24"):
    """
    GET /api/v1/hosts
    Queries discovered active hosts with status and latency.
    """
    hosts = await host_service.discover_hosts(target, "CIDR" if "/" in target else "IPv4")
    return [h.model_dump() for h in hosts]

@router.get("/{id}", response_model=dict)
async def get_host_by_id(id: str):
    """
    GET /api/v1/hosts/{id}
    Retrieves specific host record by IP address or hostname.
    """
    hosts = await host_service.discover_hosts(id, "IPv4")
    if not hosts:
        raise HTTPException(status_code=404, detail=f"Host '{id}' not found.")
    return hosts[0].model_dump()
