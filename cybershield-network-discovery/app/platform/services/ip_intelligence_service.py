import asyncio
from typing import Dict, Any
from app.platform.connectors.schemas import IPProfile
from app.platform.providers.ipinfo_provider import ipinfo_provider
from app.platform.providers.abuseipdb_provider import abuseipdb_provider
from app.platform.providers.rdap_provider import rdap_provider
from app.platform.providers.bgpview_provider import bgpview_provider

class IPIntelligenceService:
    async def lookup(self, ip: str) -> IPProfile:
        """
        Orchestrates IPInfo, AbuseIPDB, RDAP, and BGPView to construct a normalized IPProfile DTO.
        """
        ipinfo_task = ipinfo_provider.get_ip_details(ip)
        abuse_task = abuseipdb_provider.check_reputation(ip)
        rdap_task = rdap_provider.get_whois(ip)

        ipinfo_res, abuse_res, rdap_res = await asyncio.gather(
            ipinfo_task, abuse_task, rdap_task, return_exceptions=True
        )

        ip_profile = ipinfo_res if isinstance(ipinfo_res, IPProfile) else IPProfile(ip=ip)

        if isinstance(abuse_res, dict):
            ip_profile.abuse_confidence_score = abuse_res.get("abuse_confidence_score", 0)
            ip_profile.total_abuse_reports = abuse_res.get("total_reports", 0)

        if isinstance(rdap_res, dict) and not ip_profile.organization:
            ip_profile.organization = rdap_res.get("name", "Authorized Corporate Scope")

        if ip_profile.asn:
            try:
                bgp_res = await bgpview_provider.get_asn_details(ip_profile.asn)
                ip_profile.allocated_prefixes = bgp_res.allocated_prefixes
            except Exception:
                pass

        return ip_profile

ip_intelligence_service = IPIntelligenceService()
