from sqlalchemy import Column, String, Float, Integer, JSON, Text
from app.models.base import BaseModel

class IntelligenceDeviceClassification(BaseModel):
    __tablename__ = "intelligence_device_classifications"

    asset_id = Column(String, unique=True, index=True, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    predicted_device_type = Column(String, nullable=False)
    confidence_score = Column(Float, nullable=False)
    alternative_predictions = Column(JSON, nullable=True)

class IntelligenceOSPrediction(BaseModel):
    __tablename__ = "intelligence_os_predictions"

    asset_id = Column(String, unique=True, index=True, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    predicted_os = Column(String, nullable=False)
    os_family = Column(String, nullable=False)
    version_estimate = Column(String, nullable=False)
    confidence_score = Column(Float, nullable=False)
    evidence_summary = Column(Text, nullable=False)

class IntelligenceRiskAssessment(BaseModel):
    __tablename__ = "intelligence_risk_assessments"

    job_id = Column(String, unique=True, index=True, nullable=False)
    target = Column(String, nullable=False)
    overall_risk_score = Column(Float, nullable=False)
    severity_rating = Column(String, nullable=False)
    risk_factors_json = Column(JSON, nullable=True)
    confidence_score = Column(Float, default=0.96)

class IntelligenceAnomalyFinding(BaseModel):
    __tablename__ = "intelligence_anomaly_findings"

    anomaly_id = Column(String, unique=True, index=True, nullable=False)
    affected_asset = Column(String, index=True, nullable=False)
    anomaly_type = Column(String, nullable=False)
    severity = Column(String, nullable=False)
    anomaly_score = Column(Float, nullable=False)
    description = Column(Text, nullable=False)

class KnowledgeGraphNode(BaseModel):
    __tablename__ = "knowledge_graph_nodes"

    node_id = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    node_type = Column(String, index=True, nullable=False)
    category = Column(String, nullable=False)

class KnowledgeGraphEdge(BaseModel):
    __tablename__ = "knowledge_graph_edges"

    edge_id = Column(String, unique=True, index=True, nullable=False)
    source_node_id = Column(String, index=True, nullable=False)
    target_node_id = Column(String, index=True, nullable=False)
    relationship = Column(String, nullable=False)

class IntelligenceHistoricalTrend(BaseModel):
    __tablename__ = "intelligence_historical_trends"

    job_id = Column(String, index=True, nullable=False)
    audit_date = Column(String, nullable=False)
    device_growth_summary = Column(Text, nullable=False)
    risk_score_trend = Column(Float, nullable=False)
