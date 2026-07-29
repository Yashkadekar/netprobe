from typing import Optional
from pydantic import BaseModel
from app.schemas.provenance import DataProvenance

class ASNResolution(BaseModel):
    asn_number: int
    asn_name: str
    organization: str
    registry: str # ARIN, RIPE NCC, APNIC, AFRINIC, LACNIC
    country: str
    cidr: str
    prefix: str
    description: Optional[str] = None
    allocation_date: Optional[str] = None
    provenance: DataProvenance
