from typing import List, Optional, Dict, Any
from datetime import datetime, timezone
from pydantic import BaseModel, Field

class SurveillanceServiceDetail(BaseModel):
    service_name: str
    port: int
    protocol: str
    tls_supported: bool
    banner_info: Optional[str] = None
    auth_requirement: str

class VulnerabilityDetail(BaseModel):
    cve_id: str
    severity_cvss: float
    summary: str
    affected_versions: str
    fixed_version: str
    advisory_url: Optional[str] = None

class SurveillanceDeviceDetail(BaseModel):
    asset_id: str
    ip_address: str
    hostname: Optional[str] = None
    device_type: str # IP Camera, NVR, DVR, XVR, Access Controller, Intercom, IoT Gateway
    vendor: str
    model: str
    firmware_version: Optional[str] = None
    serial_number: Optional[str] = None
    operating_status: str
    network_segment: str
    services: List[SurveillanceServiceDetail]
    correlated_vulnerabilities: List[VulnerabilityDetail]
    configuration_findings: List[str]
    risk_rating: str # Critical, High, Medium, Low, Informational
    composite_risk_score: float

class AISurveillanceAnalysis(BaseModel):
    device_classification_summary: str
    deployment_role: str
    confidence_score: float
    executive_summary: str
    remediation_recommendations: List[str]

class MasterSurveillanceReport(BaseModel):
    job_id: str
    target_scope: str
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    total_surveillance_devices: int
    device_inventory: List[SurveillanceDeviceDetail]
    vendor_distribution: Dict[str, int]
    firmware_distribution: Dict[str, int]
    critical_vulnerabilities_count: int
    ai_analysis: AISurveillanceAnalysis
