from typing import List, Optional, Dict, Any
from datetime import datetime, timezone
from pydantic import BaseModel, Field

class WirelessNetworkDetail(BaseModel):
    ssid: str
    bssid: str
    frequency_band: str
    channel: int
    encryption_method: str
    auth_method: str
    signal_strength_dbm: int
    is_broadcast: bool

class AccessPointDetail(BaseModel):
    ap_id: str
    name: str
    mac_address: str
    ip_address: str
    vendor: str
    model: str
    firmware_version: str
    wlc_association: str
    assigned_clients_count: int
    confidence_score: float

class WirelessControllerDetail(BaseModel):
    controller_id: str
    name: str
    ip_address: str
    vendor: str
    model: str
    firmware_version: str
    active_ap_count: int

class WirelessClientDetail(BaseModel):
    client_id: str
    device_name: str
    mac_address: str
    ip_address: str
    vendor: str
    assigned_ap_id: str
    vlan_assignment: int
    connection_status: str
    session_duration_minutes: int

class AuthenticationAssessmentDetail(BaseModel):
    protocols_in_use: List[str]
    authentication_strength: str
    enterprise_8021x_enabled: bool
    radius_server_configured: bool
    mac_filtering_observed: bool
    open_networks_count: int
    security_eval: str

class AccessControlAnalysisDetail(BaseModel):
    mac_filtering_assessment: str
    mac_filtering_limitation_explanation: str
    recommended_alternative: str
    guest_isolation_status: str
    vlan_segmentation_quality: str

class AIBehaviorAnalysisDetail(BaseModel):
    device_clusters: List[str]
    usage_baselines: List[str]
    anomalous_events: List[str]
    confidence_score: float

class MasterWirelessReport(BaseModel):
    job_id: str
    target_scope: str
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    total_access_points: int
    total_connected_clients: int
    wireless_networks: List[WirelessNetworkDetail]
    access_points: List[AccessPointDetail]
    controllers: List[WirelessControllerDetail]
    client_inventory: List[WirelessClientDetail]
    authentication_assessment: AuthenticationAssessmentDetail
    access_control_analysis: AccessControlAnalysisDetail
    ai_behavior_analysis: AIBehaviorAnalysisDetail
    composite_risk_score: float
    wireless_posture_grade: str
    prioritized_remediation_actions: List[str]
