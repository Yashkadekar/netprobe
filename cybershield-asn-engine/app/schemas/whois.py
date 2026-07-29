from typing import Optional, List
from pydantic import BaseModel
from app.schemas.provenance import DataProvenance

class WHOISIntelligence(BaseModel):
    net_range: str
    cidr: str
    parent_organization: str
    registration_date: str
    updated_date: str
    registry: str
    address: str
    abuse_email: Optional[str] = None
    abuse_phone: Optional[str] = None
    technical_contacts: List[str]
    provenance: DataProvenance
