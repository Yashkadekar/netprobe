from sqlalchemy import Column, String, Float, JSON, Text
from app.models.base import BaseModel

class PostureAssessment(BaseModel):
    __tablename__ = "posture_assessments"

    job_id = Column(String, unique=True, index=True, nullable=False)
    target = Column(String, nullable=False)
    exposure_score = Column(Float, nullable=False)
    asset_criticality_score = Column(Float, nullable=False)
    segmentation_score = Column(Float, nullable=False)
    overall_posture = Column(String, nullable=False)
    hardening_rules_json = Column(JSON, nullable=True)
    executive_summary = Column(Text, nullable=False)
