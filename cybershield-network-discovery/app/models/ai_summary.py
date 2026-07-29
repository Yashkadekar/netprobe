from sqlalchemy import Column, String, Text, JSON
from app.models.base import BaseModel

class AISummary(BaseModel):
    __tablename__ = "ai_summaries"

    job_id = Column(String, index=True, nullable=False)
    target = Column(String, nullable=False)
    network_health = Column(String, nullable=False) # Optimal, Good, Warning, Critical
    os_statistics = Column(JSON, nullable=True)
    vendor_statistics = Column(JSON, nullable=True)
    service_distribution = Column(JSON, nullable=True)
    potential_misconfigurations = Column(JSON, nullable=True)
    executive_summary = Column(Text, nullable=False)
