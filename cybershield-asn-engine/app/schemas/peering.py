from typing import List, Dict, Any
from pydantic import BaseModel
from app.schemas.provenance import DataProvenance

class PeeringIntelligence(BaseModel):
    upstream_providers: List[str]
    downstream_networks: List[str]
    internet_exchanges: List[str]
    peering_networks: List[str]
    neighbor_asns: List[int]
    transit_providers: List[str]
    as_relationship_graph: Dict[str, Any]
    peering_statistics: Dict[str, Any]
    transit_analysis: str
    provenance: DataProvenance
