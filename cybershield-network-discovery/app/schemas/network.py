from typing import List, Optional
from pydantic import BaseModel

class NetworkEnumeration(BaseModel):
    target: str
    asn_number: Optional[int] = None
    network_name: str
    organization: str
    advertised_prefixes: List[str]
    cidr_blocks: List[str]
    ipv4_networks: List[str]
    ipv6_networks: List[str]
    total_prefixes: int
    network_summary: str
