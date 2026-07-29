from sqlalchemy import Column, String, Integer, Text, JSON
from app.models.base import BaseModel

class AIAssessment(BaseModel):
    __tablename__ = "ai_assessments"

    ip_address = Column(String, index=True, nullable=False)
    asn_number = Column(Integer, nullable=True)
    isp_risk_score = Column(Integer, nullable=False) # 0 - 100
    abuse_confidence_score = Column(Integer, nullable=False) # 0 - 100
    reputation_score = Column(Integer, nullable=False) # 0 - 100
    trust_level = Column(String, nullable=False) # High, Medium, Low, Untrusted
    threat_matrix = Column(JSON, nullable=True) # Spam, Malware, DDoS, etc.
    executive_summary = Column(Text, nullable=False)
