from sqlalchemy import Column, String, Integer, JSON, Boolean
from app.models.base import BaseModel

class BGPRoute(BaseModel):
    __tablename__ = "bgp_routes"

    asn_number = Column(Integer, index=True, nullable=False)
    prefix = Column(String, index=True, nullable=False)
    rpki_status = Column(String, nullable=False) # VALID, INVALID, UNKNOWN
    roa_validated = Column(Boolean, default=True)
    stability_score = Column(Integer, default=95)
    hijack_indicator = Column(Boolean, default=False)
    history_json = Column(JSON, nullable=True)
