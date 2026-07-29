from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class PlatformAssetContract(BaseModel):
    module_origin: str = Field("NetworkDiscoveryEngine", example="NetworkDiscoveryEngine / ASNIntel")
    device_id: str
    ip_address: str
    hostname: Optional[str] = None
    device_type: str
    operating_system: str
    confidence_score: float

class PlatformSecurityPostureContract(BaseModel):
    module_origin: str = Field("SecurityPostureEngine")
    target: str
    exposure_score: float
    overall_posture: str
    remediation_priority_count: int
