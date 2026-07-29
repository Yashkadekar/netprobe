from typing import List, Optional, Dict, Any
from pydantic import BaseModel

class SecurityControlDetail(BaseModel):
    control_id: str
    control_type: str # Firewall, WAF, IDS, IPS, ReverseProxy, VPNGateway, LoadBalancer
    vendor: str
    product_family: str
    ip_address: Optional[str] = None
    deployment_position: str # Perimeter, DMZ Gateway, Internal Subnet
    confidence_score: float
    features: List[str]

class WAFInventoryDetail(BaseModel):
    waf_detected: bool
    vendor: str
    deployment_type: str # Reverse Proxy, Cloud Anycast, Host Plugin
    protected_applications: List[str]
    ssl_termination: bool
    confidence_score: float

class SecurityInfrastructureSummary(BaseModel):
    firewalls: List[SecurityControlDetail]
    wafs: List[WAFInventoryDetail]
    ids_ips_controls: List[SecurityControlDetail]
    proxies_and_load_balancers: List[SecurityControlDetail]
    total_controls_identified: int
