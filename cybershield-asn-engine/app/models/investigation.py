from sqlalchemy import Column, String, Integer, JSON, Text
from app.models.base import BaseModel

class Investigation(BaseModel):
    __tablename__ = "investigations"

    job_id = Column(String, unique=True, index=True, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    ip_version = Column(Integer, nullable=False) # 4 or 6
    status = Column(String, default="PENDING", index=True) # PENDING, PROCESSING, COMPLETED, FAILED
    asn_number = Column(Integer, nullable=True, index=True)
    isp_name = Column(String, nullable=True, index=True)
    risk_score = Column(Integer, nullable=True)
    threat_level = Column(String, nullable=True) # Low, Medium, High
    full_report_json = Column(JSON, nullable=True)
    error_message = Column(Text, nullable=True)
