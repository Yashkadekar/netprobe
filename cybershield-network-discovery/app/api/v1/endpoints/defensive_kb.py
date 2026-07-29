from typing import List, Optional
from fastapi import APIRouter, HTTPException
from app.services.defensive_kb_service import defensive_kb_service

router = APIRouter()

@router.get("", response_model=List[dict])
async def get_defensive_kb_articles(category: Optional[str] = None):
    """
    GET /api/v1/knowledge-base
    Queries educational defensive security architecture topics (Zero Trust, DMZ, WAF, Firewalls).
    """
    topics = await defensive_kb_service.get_all_topics(category)
    return [t.model_dump() for t in topics]

@router.get("/{id}", response_model=dict)
async def get_defensive_kb_topic_by_id(id: str):
    """
    GET /api/v1/knowledge-base/{id}
    Retrieves specific defensive knowledge base topic by ID.
    """
    topic = await defensive_kb_service.get_topic_by_id(id)
    if not topic:
        raise HTTPException(status_code=404, detail=f"Knowledge base topic '{id}' not found.")
    return topic.model_dump()
