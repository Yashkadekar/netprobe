from sqlalchemy import Column, String, Float, Integer, JSON, Text, Boolean
from app.models.base import BaseModel

class SurveillanceDeviceRecord(BaseModel):
    __tablename__ = "surveillance_device_records"

    asset_id = Column(String, unique=True, index=True, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    hostname = Column(String, nullable=True)
    device_type = Column(String, nullable=False) # IP Camera, NVR, DVR, XVR, Access Controller, Intercom, IoT Gateway
    vendor = Column(String, index=True, nullable=False)
    model = Column(String, nullable=False)
    firmware_version = Column(String, nullable=True)
    serial_number = Column(String, nullable=True)
    operating_status = Column(String, default="ONLINE")
    network_segment = Column(String, nullable=True)
    risk_rating = Column(String, default="LOW") # Critical, High, Medium, Low, Informational
    composite_risk_score = Column(Float, default=15.0)
    details_json = Column(JSON, nullable=True)

class VulnerabilityReference(BaseModel):
    __tablename__ = "vulnerability_references"

    cve_id = Column(String, unique=True, index=True, nullable=False)
    vendor = Column(String, index=True, nullable=False)
    model_family = Column(String, nullable=True)
    severity_cvss = Column(Float, nullable=False)
    cvss_vector = Column(String, nullable=True)
    summary = Column(Text, nullable=False)
    affected_versions = Column(String, nullable=False)
    fixed_version = Column(String, nullable=False)
    advisory_url = Column(String, nullable=True)

class SurveillanceServiceRecord(BaseModel):
    __tablename__ = "surveillance_service_records"

    asset_id = Column(String, index=True, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    service_name = Column(String, nullable=False) # RTSP, ONVIF, HTTP, SDK
    port = Column(Integer, nullable=False)
    protocol = Column(String, default="TCP")
    tls_supported = Column(Boolean, default=False)
    banner = Column(Text, nullable=True)
    auth_requirement = Column(String, nullable=True)
