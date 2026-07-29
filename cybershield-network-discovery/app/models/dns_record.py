from sqlalchemy import Column, String, JSON
from app.models.base import BaseModel

class DNSRecord(BaseModel):
    __tablename__ = "dns_records"

    ip_address = Column(String, index=True, nullable=False)
    forward_dns = Column(String, nullable=True)
    reverse_dns = Column(String, nullable=True)
    associated_domains = Column(JSON, nullable=True)
