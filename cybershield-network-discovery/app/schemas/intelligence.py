from typing import List, Optional, Dict, Any
from datetime import datetime, timezone
from pydantic import BaseModel, Field

class DeviceClassificationDetail(BaseModel):
    asset_id: str
    ip_address: str
    predicted_device_type: str
    confidence_score: float
    alternative_predictions: List[str]

class OSPredictionDetail(BaseModel):
    asset_id: str
    ip_address: str
    predicted_os: str
    os_family: str
    version_estimate: str
    confidence_score: float
    evidence_summary: str

class RiskScoringDetail(BaseModel):
    overall_risk_score: float # 0 - 100
    severity_rating: str # Critical, High, Medium, Low
    risk_factors: List[str]
    confidence_score: float

class AnomalyFindingDetail(BaseModel):
    anomaly_id: str
    affected_asset: str
    anomaly_type: str
    severity: str
    anomaly_score: float
    description: str

class KnowledgeGraphNodeDetail(BaseModel):
    id: str
    name: str
    type: str
    category: str

class KnowledgeGraphEdgeDetail(BaseModel):
    source: str
    target: str
    relationship: str

class KnowledgeGraphDetail(BaseModel):
    nodes: List[KnowledgeGraphNodeDetail]
    edges: List[KnowledgeGraphEdgeDetail]

class HistoricalTrendDetail(BaseModel):
    device_growth_summary: str
    risk_score_trend: float
    service_changes_count: int

class LLMExecutiveSummaryDetail(BaseModel):
    executive_summary: str
    technical_summary: str
    soc_analyst_alert: str
    compliance_summary: str

class MasterIntelligenceReport(BaseModel):
    job_id: str
    target_scope: str
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    device_classifications: List[DeviceClassificationDetail]
    os_predictions: List[OSPredictionDetail]
    risk_assessment: RiskScoringDetail
    anomalies: List[AnomalyFindingDetail]
    knowledge_graph: KnowledgeGraphDetail
    historical_trends: HistoricalTrendDetail
    llm_summaries: LLMExecutiveSummaryDetail
    prioritized_remediations: List[str]
