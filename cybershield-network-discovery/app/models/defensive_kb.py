from sqlalchemy import Column, String, Text, JSON
from app.models.base import BaseModel

class DefensiveKBArticle(BaseModel):
    __tablename__ = "defensive_kb_articles"

    topic_id = Column(String, unique=True, index=True, nullable=False)
    title = Column(String, nullable=False)
    category = Column(String, index=True, nullable=False) # Firewall, IDS/IPS, WAF, DMZ, ZeroTrust, Hardening
    threats_mitigated = Column(JSON, nullable=True)
    deployment_patterns = Column(Text, nullable=False)
    hardening_practices = Column(Text, nullable=False)
