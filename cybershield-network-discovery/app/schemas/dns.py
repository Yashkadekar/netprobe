from typing import List, Optional
from pydantic import BaseModel

class DNSIntelligence(BaseModel):
    ip_address: str
    forward_dns: Optional[str] = None
    reverse_dns: Optional[str] = None
    hostnames: List[str]
    dns_records: List[Dict[str, str]] if False else List[dict]
    domain_associations: List[str]
