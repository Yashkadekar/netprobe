from typing import Dict, Any
from app.platform.connectors.schemas import ThreatIntel
from app.platform.services.ip_intelligence_service import ip_intelligence_service

class ThreatIntelligenceService:
    async def check_ip_threat(self, ip: str) -> ThreatIntel:
        ip_profile = await ip_intelligence_service.lookup(ip)
        
        threat_level = "LOW"
        if ip_profile.abuse_confidence_score > 75:
            threat_level = "CRITICAL"
        elif ip_profile.abuse_confidence_score > 40:
            threat_level = "HIGH"
        elif ip_profile.abuse_confidence_score > 15:
            threat_level = "MEDIUM"

        return ThreatIntel(
            target=ip,
            threat_level=threat_level,
            ip_profile=ip_profile,
            summary=f"Threat intelligence evaluation complete for {ip}. Abuse score: {ip_profile.abuse_confidence_score}/100."
        )

threat_intelligence_service = ThreatIntelligenceService()
