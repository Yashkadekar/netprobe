from sqlalchemy import Column, String, Float, Integer, JSON, Text, Boolean
from app.models.base import BaseModel

class WirelessNetworkRecord(BaseModel):
    __tablename__ = "wireless_network_records"

    ssid = Column(String, index=True, nullable=False)
    bssid = Column(String, unique=True, index=True, nullable=False)
    frequency_band = Column(String, nullable=False) # 2.4GHz, 5GHz, 6GHz
    channel = Column(Integer, nullable=False)
    encryption_method = Column(String, nullable=False) # WPA3 Enterprise, WPA2 Personal, Open
    auth_method = Column(String, nullable=False) # 802.1X EAP-TLS, PSK, CaptivePortal
    signal_strength_dbm = Column(Integer, default=-55)
    is_broadcast = Column(Boolean, default=True)

class AccessPointRecord(BaseModel):
    __tablename__ = "access_point_records"

    ap_id = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    mac_address = Column(String, index=True, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    vendor = Column(String, index=True, nullable=False)
    model = Column(String, nullable=False)
    firmware_version = Column(String, nullable=True)
    wlc_association = Column(String, nullable=True)
    assigned_clients_count = Column(Integer, default=0)
    details_json = Column(JSON, nullable=True)

class WirelessControllerRecord(BaseModel):
    __tablename__ = "wireless_controller_records"

    controller_id = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    vendor = Column(String, nullable=False)
    model = Column(String, nullable=False)
    firmware_version = Column(String, nullable=False)
    active_ap_count = Column(Integer, default=0)

class WirelessClientRecord(BaseModel):
    __tablename__ = "wireless_client_records"

    client_id = Column(String, unique=True, index=True, nullable=False)
    device_name = Column(String, nullable=True)
    mac_address = Column(String, index=True, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    vendor = Column(String, nullable=False)
    assigned_ap_id = Column(String, index=True, nullable=False)
    vlan_assignment = Column(Integer, default=10)
    connection_status = Column(String, default="CONNECTED")
    session_duration_minutes = Column(Integer, default=45)

class WirelessRiskAssessment(BaseModel):
    __tablename__ = "wireless_risk_assessments"

    job_id = Column(String, unique=True, index=True, nullable=False)
    target = Column(String, nullable=False)
    risk_score = Column(Float, nullable=False)
    posture_grade = Column(String, nullable=False)
    recommendations_json = Column(JSON, nullable=True)
