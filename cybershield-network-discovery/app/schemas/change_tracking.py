from typing import List, Dict, Any
from pydantic import BaseModel

class NetworkChangeEvent(BaseModel):
    event_type: str # NEW_DEVICE, REMOVED_DEVICE, IP_CHANGE, HOSTNAME_CHANGE, SERVICE_CHANGE, OS_CHANGE
    entity_id: str
    ip_address: str
    timestamp: str
    change_details: Dict[str, Any]

class ChangeHistory(BaseModel):
    new_devices: List[str]
    removed_devices: List[str]
    ip_changes: List[Dict[str, Any]]
    hostname_changes: List[Dict[str, Any]]
    service_changes: List[Dict[str, Any]]
    os_changes: List[Dict[str, Any]]
    network_growth_summary: str
