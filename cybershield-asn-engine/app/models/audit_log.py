from sqlalchemy import Column, String, JSON
from app.models.base import BaseModel

class AuditLog(BaseModel):
    __tablename__ = "audit_logs"

    action = Column(String, index=True, nullable=False)
    user_id = Column(String, nullable=True)
    ip_address = Column(String, nullable=True)
    request_details = Column(JSON, nullable=True)
    status_code = Column(String, nullable=True)
