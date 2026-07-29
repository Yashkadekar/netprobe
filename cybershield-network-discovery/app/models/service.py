from sqlalchemy import Column, String, Integer, Boolean, Text
from app.models.base import BaseModel

class ServiceRecord(BaseModel):
    __tablename__ = "service_records"

    ip_address = Column(String, index=True, nullable=False)
    port = Column(Integer, index=True, nullable=False)
    protocol = Column(String, default="TCP") # TCP, UDP
    service_name = Column(String, nullable=False) # HTTP, HTTPS, SSH, DNS, RDP, MySQL
    product_name = Column(String, nullable=True)
    service_version = Column(String, nullable=True)
    encryption_supported = Column(Boolean, default=False)
    banner = Column(Text, nullable=True)
