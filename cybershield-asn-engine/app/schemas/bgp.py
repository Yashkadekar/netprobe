from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from app.schemas.provenance import DataProvenance

class PrefixDetail(BaseModel):
    prefix: str
    cidr: str
    ip_version: int
    route_origin: str
    visibility: str

class IPPrefixEnumeration(BaseModel):
    announced_prefixes: List[PrefixDetail]
    cidr_blocks: List[str]
    ipv4_ranges: List[str]
    ipv6_ranges: List[str]
    number_of_prefixes: int
    number_of_advertised_networks: int
    route_origin_asn: str
    prefix_statistics: Dict[str, Any]
    route_visibility: str
    provenance: DataProvenance

class BGPIntelligence(BaseModel):
    origin_asn: str
    prefix_history: List[dict]
    route_changes_count: int
    prefix_hijacking_indicators: bool
    route_stability_score: int # 0 to 100
    rpki_status: str # VALID, INVALID, UNKNOWN
    roa_validation: bool
    historical_announcements: List[str]
    provenance: DataProvenance
