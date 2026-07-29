from typing import Optional, List
from datetime import datetime, timezone
from pydantic import BaseModel, Field
from app.schemas.asn import ASNResolution
from app.schemas.bgp import IPPrefixEnumeration, BGPIntelligence
from app.schemas.isp import ISPProfile
from app.schemas.peering import PeeringIntelligence
from app.schemas.multi_asn import MultiASNDetection
from app.schemas.whois import WHOISIntelligence
from app.schemas.dns import DNSIntelligence
from app.schemas.ai_risk import AIRiskAnalysis

class MasterIntelligenceReport(BaseModel):
    job_id: str
    input_ip: str
    ip_version: int
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    # 10 Modules
    asn_details: ASNResolution
    prefix_enumeration: IPPrefixEnumeration
    isp_profile: ISPProfile
    peering_intelligence: PeeringIntelligence
    multi_asn_detection: MultiASNDetection
    whois_intelligence: WHOISIntelligence
    bgp_intelligence: BGPIntelligence
    dns_intelligence: DNSIntelligence
    ai_risk_analysis: AIRiskAnalysis

class InvestigationStatusResponse(BaseModel):
    job_id: str
    ip_address: str
    status: str # PENDING, PROCESSING, COMPLETED, FAILED
    risk_score: Optional[int] = None
    threat_level: Optional[str] = None
    created_at: str
    report: Optional[MasterIntelligenceReport] = None
    error: Optional[str] = None
