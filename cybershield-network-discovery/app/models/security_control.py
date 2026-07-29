from sqlalchemy import Column, String, Float, JSON
from app.models.base import BaseModel

class SecurityControlRecord(BaseModel):
    __tablename__ = "security_controls"

    control_id = Column(String, unique=True, index=True, nullable=False)
    control_type = Column(String, index=True, nullable=False) # Firewall, WAF, IDS, IPS, ReverseProxy, VPNGateway, LoadBalancer
    vendor = Column(String, nullable=False)
    product_family = Column(String, nullable=True)
    ip_address = Column(String, index=True, nullable=True)
    deployment_position = Column(String, nullable=False) # Perimeter, DMZ Gateway, Internal Subnet
    confidence_score = Column(Float, default=0.95)
    details_json = Column(JSON, nullable=True)
