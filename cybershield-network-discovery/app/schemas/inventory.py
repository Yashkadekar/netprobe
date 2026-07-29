from typing import List, Optional
from pydantic import BaseModel
from app.schemas.device import DeviceFingerprint
from app.schemas.service import ExposedService

class AssetInventoryItem(BaseModel):
    device_id: str
    ip_address: str
    hostname: Optional[str] = None
    device_type: str
    operating_system: str
    vendor: str
    network: str
    services: List[ExposedService]
    discovery_time: str
    last_updated: str
