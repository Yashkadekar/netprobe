from typing import List, Optional, Dict, Any
from datetime import datetime, timezone
from pydantic import BaseModel, Field

from app.schemas.network import NetworkEnumeration
from app.schemas.subnet import SubnetDetail
from app.schemas.host import DiscoveredHost
from app.schemas.device import DeviceFingerprint
from app.schemas.service import ExposedService
from app.schemas.topology import TopologyRelationship
from app.schemas.dns import DNSIntelligence
from app.schemas.inventory import AssetInventoryItem
from app.schemas.change_tracking import ChangeHistory
from app.schemas.ai_analysis import AINetworkAnalysis

from app.schemas.service_inventory import ServiceInventorySummary
from app.schemas.security_infra import SecurityInfrastructureSummary, WAFInventoryDetail
from app.schemas.posture import (
    FirewallAnalysisResult, IDSIPSAssessmentResult, DMZAnalysisResult, AISecurityPostureAssessment
)
from app.schemas.defensive_kb import DefensiveKBTopic

class MasterDiscoveryReport(BaseModel):
    job_id: str
    target: str
    scan_timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    # Modules 1 - 10
    network_enumeration: NetworkEnumeration
    subnets: List[SubnetDetail]
    hosts: List[DiscoveredHost]
    devices: List[DeviceFingerprint]
    services: List[ExposedService]
    topology: TopologyRelationship
    dns_intelligence: List[DNSIntelligence]
    inventory: List[AssetInventoryItem]
    change_history: ChangeHistory
    ai_analysis: AINetworkAnalysis

    # Modules 11 - 20
    service_inventory_summary: ServiceInventorySummary
    security_infrastructure: SecurityInfrastructureSummary
    firewall_analysis: FirewallAnalysisResult
    ids_ips_assessment: IDSIPSAssessmentResult
    dmz_analysis: DMZAnalysisResult
    waf_inventory: List[WAFInventoryDetail]
    security_posture_assessment: AISecurityPostureAssessment
    defensive_knowledge_base: List[DefensiveKBTopic]
    export_formats_available: List[str] = Field(default_factory=lambda: ["JSON", "PDF", "CSV", "GraphML", "Mermaid", "OpenAPI"])

class ScanJobStatusResponse(BaseModel):
    job_id: str
    target: str
    status: str
    discovered_hosts_count: int
    discovered_services_count: int
    created_at: str
    report: Optional[MasterDiscoveryReport] = None
    error: Optional[str] = None
