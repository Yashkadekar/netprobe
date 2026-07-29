from sqlalchemy import Column, String, Integer, DateTime, Text, JSON
from app.models.base import BaseModel

class ASNRecord(BaseModel):
    __tablename__ = "asn_records"

    asn_number = Column(Integer, unique=True, index=True, nullable=False)
    asn_name = Column(String, nullable=False)
    organization = Column(String, nullable=False)
    registry = Column(String, nullable=False) # ARIN, RIPE, APNIC, etc.
    country = Column(String, nullable=False)
    cidr = Column(String, nullable=True)
    prefix = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    allocation_date = Column(String, nullable=True)
    raw_data = Column(JSON, nullable=True)
