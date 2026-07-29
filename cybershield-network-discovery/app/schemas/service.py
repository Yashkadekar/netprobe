from typing import Optional
from pydantic import BaseModel

class ExposedService(BaseModel):
    ip_address: str
    port: int
    protocol: str
    service_name: str
    product_name: Optional[str] = None
    service_version: Optional[str] = None
    encryption_supported: bool
    service_banner: Optional[str] = None
