from typing import Dict, Any, List
from pydantic import BaseModel, Field
from app.schemas.provenance import DataProvenance

class ThreatCategory(BaseModel):
    activity_detected: bool
    incident_count: int
    severity: str # LOW, MEDIUM, HIGH, CRITICAL

class AIRiskAnalysis(BaseModel):
    isp_risk_score: int = Field(..., ge=0, le=100, description="ISP Risk score 0-100")
    abuse_confidence_score: int = Field(..., ge=0, le=100)
    reputation_score: int = Field(..., ge=0, le=100)
    trust_level: str = Field(..., example="Trusted / Low Risk / High Risk")
    
    threat_indicators: Dict[str, Any] # spam_history, malware_hosting, botnet_activity, ddos_history, phishing_activity
    public_incidents: List[str]
    security_reputation_summary: str
    executive_summary: str = Field(..., description="Human-readable executive summary explaining network risk level")
    provenance: DataProvenance
