from datetime import datetime, timezone
from typing import Dict, Any
from pydantic import BaseModel, Field

class BasePlatformEvent(BaseModel):
    event_id: str
    event_name: str
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

class AssetDiscoveredEvent(BasePlatformEvent):
    event_name: str = "ASSET_DISCOVERED"
    device_id: str
    ip_address: str
    device_type: str
    operating_system: str

class SecurityPostureChangedEvent(BasePlatformEvent):
    event_name: str = "SECURITY_POSTURE_CHANGED"
    target: str
    exposure_score: float
    network_health: str
