from typing import List, Dict, Any
from pydantic import BaseModel

class AINetworkAnalysis(BaseModel):
    network_health_summary: str
    asset_distribution: Dict[str, int]
    operating_system_statistics: Dict[str, int]
    vendor_statistics: Dict[str, int]
    service_distribution: Dict[str, int]
    inventory_completeness_score: float # 0.0 to 100.0
    potential_misconfigurations: List[str]
    executive_summary: str
    hardening_recommendations: List[str]
