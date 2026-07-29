from typing import List, Dict, Any
from pydantic import BaseModel

class TopologyRelationship(BaseModel):
    parent_network: str
    child_subnets: List[str]
    gateway_relationships: Dict[str, Any]
    routing_information: List[str]
    device_relationships: List[Dict[str, Any]]
    network_segments: List[str]
