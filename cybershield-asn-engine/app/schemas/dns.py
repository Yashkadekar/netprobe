from typing import Optional, List
from pydantic import BaseModel
from app.schemas.provenance import DataProvenance

class DNSIntelligence(BaseModel):
    ptr_lookup: Optional[str] = None
    reverse_dns: Optional[str] = None
    forward_validation: bool
    hostname_discovery: List[str]
    dns_consistency_check: str # CONSISTENT, MISMATCH, NOT_CONFIGURED
    provenance: DataProvenance
