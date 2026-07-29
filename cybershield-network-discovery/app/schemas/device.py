from typing import Optional, Dict, Any
from pydantic import BaseModel

class DeviceFingerprint(BaseModel):
    device_id: str
    ip_address: str
    device_type: str # Server, Router, Switch, Firewall, Workstation, IoT
    operating_system: str
    os_version: Optional[str] = None
    vendor: str
    manufacturer: str
    hostname: Optional[str] = None
    hardware_platform: Optional[str] = None
    network_role: str
    confidence_score: float
