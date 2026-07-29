from typing import Optional, Dict
from pydantic import BaseModel
from app.schemas.provenance import DataProvenance

class ISPProfile(BaseModel):
    isp_name: str
    parent_organization: Optional[str] = None
    headquarters: Optional[str] = None
    country: str
    website: Optional[str] = None
    noc_contact: Optional[str] = None
    abuse_contact: Optional[str] = None
    technical_contact: Optional[str] = None
    support_contact: Optional[str] = None
    registry_information: str
    network_description: str
    organization_type: str
    business_category: str
    provenance: DataProvenance
