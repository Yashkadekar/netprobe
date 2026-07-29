from typing import List, Dict, Any
from pydantic import BaseModel
from app.schemas.provenance import DataProvenance

class AssociatedASN(BaseModel):
    asn_number: int
    asn_name: str
    country: str
    prefix_count: int
    active_status: str
    relationship: str

class MultiASNDetection(BaseModel):
    has_multiple_asns: bool
    organization_name: str
    associated_asns: List[AssociatedASN]
    organization_mapping: Dict[str, Any]
    total_asns_owned: int
    provenance: DataProvenance
