from sqlalchemy import Column, String, Float, JSON
from app.models.base import BaseModel

class DeviceRecord(BaseModel):
    __tablename__ = "device_records"

    device_id = Column(String, unique=True, index=True, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    device_type = Column(String, nullable=False) # Server, Router, Switch, Firewall, Workstation, IoT
    operating_system = Column(String, nullable=False)
    os_version = Column(String, nullable=True)
    vendor = Column(String, nullable=False)
    hardware_platform = Column(String, nullable=True)
    network_role = Column(String, nullable=True)
    confidence_score = Column(Float, default=0.9)
    metadata_json = Column(JSON, nullable=True)
