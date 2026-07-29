from sqlalchemy import Column, String, Integer, Float
from app.models.base import BaseModel

class SubnetRecord(BaseModel):
    __tablename__ = "subnet_records"

    cidr = Column(String, unique=True, index=True, nullable=False)
    network_address = Column(String, nullable=False)
    broadcast_address = Column(String, nullable=True)
    gateway_address = Column(String, nullable=True)
    total_hosts = Column(Integer, nullable=False)
    active_hosts_count = Column(Integer, default=0)
    utilization_percentage = Column(Float, default=0.0)
    subnet_classification = Column(String, default="Internal Network") # DMZ, Internal, Management, Cloud
