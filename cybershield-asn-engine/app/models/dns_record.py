from sqlalchemy import Column, String, Boolean, JSON
from app.models.base import BaseModel

class DNSRecord(BaseModel):
    __tablename__ = "dns_records"

    ip_address = Column(String, index=True, nullable=False)
    ptr_record = Column(String, nullable=True)
    forward_verified = Column(Boolean, default=False)
    consistency_check = Column(String, nullable=True)
    discovered_hostnames = Column(JSON, nullable=True)
