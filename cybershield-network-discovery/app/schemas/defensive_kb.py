from typing import List
from pydantic import BaseModel

class DefensiveKBTopic(BaseModel):
    topic_id: str
    title: str
    category: str # Firewall, IDS/IPS, WAF, DMZ, ZeroTrust, Hardening
    overview: str
    threats_mitigated: List[str]
    deployment_patterns: List[str]
    hardening_practices: List[str]
