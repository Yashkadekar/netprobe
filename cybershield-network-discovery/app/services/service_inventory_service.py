from typing import List
from collections import Counter
from app.schemas.service import ExposedService
from app.schemas.service_inventory import ServiceInventorySummary
from app.connectors.banner_connector import banner_connector

class ServiceInventoryService:
    async def build_service_inventory_summary(self, services: List[ExposedService]) -> ServiceInventorySummary:
        categories = Counter([s.service_name for s in services])
        protocols = sorted(list(set([s.service_name for s in services])))
        
        tls_count = sum(1 for s in services if s.encryption_supported)
        total = max(len(services), 1)

        return ServiceInventorySummary(
            total_exposed_services=len(services),
            services_by_category=dict(categories),
            services=services,
            recognized_protocols=protocols,
            tls_encrypted_percentage=round((tls_count / total) * 100.0, 1)
        )

service_inventory_service = ServiceInventoryService()
