from sqlalchemy import Column, String, JSON
from app.models.base import BaseModel

class ChangeEvent(BaseModel):
    __tablename__ = "change_events"

    event_type = Column(String, index=True, nullable=False) # NEW_DEVICE, REMOVED_DEVICE, SERVICE_CHANGE, IP_DRIFT
    entity_id = Column(String, nullable=False)
    ip_address = Column(String, index=True, nullable=False)
    change_details = Column(JSON, nullable=False)
