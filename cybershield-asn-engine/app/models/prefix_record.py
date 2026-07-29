from sqlalchemy import Column, String, Integer, JSON
from app.models.base import BaseModel

class PrefixRecord(BaseModel):
    __tablename__ = "prefix_records"

    asn_number = Column(Integer, index=True, nullable=False)
    prefix = Column(String, index=True, nullable=False)
    cidr = Column(String, nullable=False)
    ip_version = Column(Integer, nullable=False)
    route_origin = Column(String, nullable=True)
    visibility_score = Column(String, nullable=True)
    meta_info = Column(JSON, nullable=True)
