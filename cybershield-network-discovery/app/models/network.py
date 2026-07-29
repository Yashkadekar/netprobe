from sqlalchemy import Column, String, Integer, JSON
from app.models.base import BaseModel

class NetworkRecord(BaseModel):
    __tablename__ = "network_records"

    asn_number = Column(Integer, index=True, nullable=True)
    network_name = Column(String, index=True, nullable=False)
    organization = Column(String, nullable=False)
    country = Column(String, nullable=True)
    total_prefixes = Column(Integer, default=1)
    advertised_cidrs = Column(JSON, nullable=True)
