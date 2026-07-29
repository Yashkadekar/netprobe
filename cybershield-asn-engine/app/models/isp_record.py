from sqlalchemy import Column, String, Text, JSON
from app.models.base import BaseModel

class ISPRecord(BaseModel):
    __tablename__ = "isp_records"

    isp_name = Column(String, index=True, nullable=False)
    parent_organization = Column(String, nullable=True)
    headquarters = Column(String, nullable=True)
    country = Column(String, nullable=True)
    website = Column(String, nullable=True)
    noc_contact = Column(String, nullable=True)
    abuse_contact = Column(String, nullable=True)
    tech_contact = Column(String, nullable=True)
    support_contact = Column(String, nullable=True)
    organization_type = Column(String, nullable=True)
    business_category = Column(String, nullable=True)
    contacts_json = Column(JSON, nullable=True)
