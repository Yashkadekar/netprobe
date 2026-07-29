from typing import List, Optional
from pydantic import BaseModel
from app.schemas.service import ExposedService

class ServiceInventorySummary(BaseModel):
    total_exposed_services: int
    services_by_category: dict
    services: List[ExposedService]
    recognized_protocols: List[str]
    tls_encrypted_percentage: float
