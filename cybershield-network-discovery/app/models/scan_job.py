from sqlalchemy import Column, String, Integer, JSON, Text
from app.models.base import BaseModel

class ScanJob(BaseModel):
    __tablename__ = "scan_jobs"

    job_id = Column(String, unique=True, index=True, nullable=False)
    target = Column(String, index=True, nullable=False)
    target_type = Column(String, nullable=False) # ASN, IPv4, IPv6, CIDR
    status = Column(String, default="PENDING", index=True) # PENDING, PROCESSING, COMPLETED, FAILED
    discovered_hosts_count = Column(Integer, default=0)
    discovered_services_count = Column(Integer, default=0)
    full_report_json = Column(JSON, nullable=True)
    error_message = Column(Text, nullable=True)
