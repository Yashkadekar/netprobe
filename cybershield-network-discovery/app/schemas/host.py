from typing import Optional
from pydantic import BaseModel

class DiscoveredHost(BaseModel):
    ip_address: str
    response_status: str # ONLINE, OFFLINE
    latency_ms: Optional[float] = None
    mac_address: Optional[str] = None
    hostname: Optional[str] = None
    dns_name: Optional[str] = None
    discovery_method: str
    first_seen: str
    last_seen: str
