from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

class MACVendor(BaseModel):
    mac_address: str
    oui_prefix: str
    vendor_name: str
    is_well_known: bool = True
    source: str = "MacVendors API"

class ASNInformation(BaseModel):
    asn: str
    organization: str
    country: str
    allocated_prefixes: List[str] = Field(default_factory=list)
    registry: str = "RIPE / ARIN"
    rpki_status: str = "VALID"
    source: str = "BGPView API"

class IPProfile(BaseModel):
    ip: str
    asn: Optional[str] = None
    organization: Optional[str] = None
    country: Optional[str] = None
    city: Optional[str] = None
    hostname: Optional[str] = None
    reputation_score: float = 0.0
    abuse_confidence_score: int = 0
    total_abuse_reports: int = 0
    is_tor_node: bool = False
    is_vpn_node: bool = False
    is_public_proxy: bool = False
    allocated_prefixes: List[str] = Field(default_factory=list)
    source: str = "Aggregated IP Intelligence"

class CVEProfile(BaseModel):
    cve_id: str
    description: str
    cvss_score: float
    severity: str
    vector_string: Optional[str] = None
    is_known_exploited: bool = False # Correlated with CISA KEV
    cisa_action_required: Optional[str] = None
    published_date: Optional[str] = None
    source: str = "NVD / CISA KEV"

class VendorProfile(BaseModel):
    vendor_name: str
    device_category: str
    mac_oui: Optional[str] = None
    known_cves: List[CVEProfile] = Field(default_factory=list)

class ThreatIntel(BaseModel):
    target: str
    threat_level: str # LOW, MEDIUM, HIGH, CRITICAL
    ip_profile: Optional[IPProfile] = None
    cve_findings: List[CVEProfile] = Field(default_factory=list)
    summary: str
