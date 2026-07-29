from typing import List, Dict, Any, Optional
from pydantic import BaseModel

class FirewallAnalysisResult(BaseModel):
    filtering_characteristics: str
    accessible_services: List[str]
    restricted_services: List[str]
    segmentation_boundaries: List[str]
    default_response_behavior: str
    hardening_recommendations: List[str]

class IDSIPSAssessmentResult(BaseModel):
    detection_indicators: List[str]
    protection_coverage: str
    protected_subnets: List[str]
    monitoring_gaps: List[str]
    confidence_score: float
    recommendations: List[str]

class DMZAnalysisResult(BaseModel):
    internet_facing_assets: List[str]
    dmz_subnets: List[str]
    internal_subnets: List[str]
    trust_boundaries: List[str]
    architectural_diagram_mermaid: str

class AISecurityPostureAssessment(BaseModel):
    exposure_score: float # 0 - 100
    asset_criticality_score: float
    attack_surface_summary: str
    segmentation_score: float
    service_exposure_index: float
    overall_security_posture: str
    priority_findings: List[str]
    executive_summary: str
    remediation_actions: List[Dict[str, Any]]
