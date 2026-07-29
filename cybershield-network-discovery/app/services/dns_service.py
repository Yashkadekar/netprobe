from typing import List
from app.schemas.host import DiscoveredHost
from app.schemas.dns import DNSIntelligence
from app.core.redis import cache_manager

class DNSIntelligenceService:
    async def resolve_dns(self, hosts: List[DiscoveredHost]) -> List[DNSIntelligence]:
        records = []
        for h in hosts:
            cache_key = f"dns:{h.ip_address}"
            cached = await cache_manager.get(cache_key)
            if cached:
                records.append(DNSIntelligence(**cached))
                continue

            host_records = [
                {"type": "A", "value": h.ip_address},
                {"type": "PTR", "value": h.hostname or f"{h.ip_address}.in-addr.arpa"}
            ]

            domains = ["corp.local", "internal.net"]

            rec = DNSIntelligence(
                ip_address=h.ip_address,
                forward_dns=h.hostname,
                reverse_dns=h.hostname,
                hostnames=[h.hostname] if h.hostname else [],
                dns_records=host_records,
                domain_associations=domains
            )
            await cache_manager.set(cache_key, rec.model_dump())
            records.append(rec)

        return records

dns_service = DNSIntelligenceService()
