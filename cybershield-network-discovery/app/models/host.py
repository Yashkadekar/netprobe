from sqlalchemy import Column, String, Integer, Float, DateTime
from app.models.base import BaseModel

class HostRecord(BaseModel):
    __tablename__ = "host_records"

    ip_address = Column(String, unique=True, index=True, nullable=False)
    hostname = Column(String, index=True, nullable=True)
    mac_address = Column(String, nullable=True)
    status = Column(String, default="ONLINE") # ONLINE, OFFLINE
    latency_ms = Column(Float, nullable=True)
    discovery_method = Column(String, default="ICMP Ping / TCP Probe")
    first_seen = Column(DateTime, nullable=False)
    last_seen = Column(DateTime, nullable=False)
