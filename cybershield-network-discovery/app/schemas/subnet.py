from typing import Optional
from pydantic import BaseModel

class SubnetDetail(BaseModel):
    cidr: str
    network_address: str
    broadcast_address: Optional[str] = None
    gateway_address: Optional[str] = None
    number_of_hosts: int
    active_hosts_count: int
    address_utilization: float # percentage 0-100
    subnet_classification: str # DMZ, Internal, Management, Cloud
