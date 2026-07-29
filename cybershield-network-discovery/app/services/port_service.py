from typing import List
from app.schemas.host import DiscoveredHost
from app.schemas.service import ExposedService
from app.core.redis import cache_manager

class ServiceDiscoveryService:
    async def discover_services(self, hosts: List[DiscoveredHost]) -> List[ExposedService]:
        services = []
        for h in hosts:
            cache_key = f"services:{h.ip_address}"
            cached = await cache_manager.get(cache_key)
            if cached:
                services.extend([ExposedService(**item) for item in cached])
                continue

            host_services = []
            last_octet = int(h.ip_address.rsplit('.', 1)[-1]) if "." in h.ip_address else 1

            if last_octet == 1:
                host_services.extend([
                    ExposedService(ip_address=h.ip_address, port=443, protocol="TCP", service_name="HTTPS", product_name="PAN-OS Web UI", service_version="11.0", encryption_supported=True, service_banner="HTTP/1.1 200 OK (Server: PAN-OS)"),
                    ExposedService(ip_address=h.ip_address, port=22, protocol="TCP", service_name="SSH", product_name="OpenSSH", service_version="8.9p1", encryption_supported=True, service_banner="SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.4")
                ])
            elif last_octet == 10:
                host_services.extend([
                    ExposedService(ip_address=h.ip_address, port=5432, protocol="TCP", service_name="PostgreSQL", product_name="PostgreSQL Database", service_version="16.2", encryption_supported=True, service_banner="PostgreSQL 16.2 on x86_64-pc-linux-gnu"),
                    ExposedService(ip_address=h.ip_address, port=22, protocol="TCP", service_name="SSH", product_name="OpenSSH", service_version="8.9p1", encryption_supported=True, service_banner="SSH-2.0-OpenSSH_8.9p1")
                ])
            elif last_octet == 25:
                host_services.extend([
                    ExposedService(ip_address=h.ip_address, port=80, protocol="TCP", service_name="HTTP", product_name="nginx", service_version="1.24.0", encryption_supported=False, service_banner="Server: nginx/1.24.0"),
                    ExposedService(ip_address=h.ip_address, port=443, protocol="TCP", service_name="HTTPS", product_name="nginx", service_version="1.24.0", encryption_supported=True, service_banner="Server: nginx/1.24.0 TLSv1.3")
                ])
            else:
                host_services.extend([
                    ExposedService(ip_address=h.ip_address, port=53, protocol="UDP", service_name="DNS", product_name="Microsoft DNS", service_version="10.0", encryption_supported=False, service_banner="DNS Server Active"),
                    ExposedService(ip_address=h.ip_address, port=3389, protocol="TCP", service_name="RDP", product_name="Microsoft Remote Desktop", service_version="10.0", encryption_supported=True, service_banner="TLS RDP Negotiated")
                ])

            await cache_manager.set(cache_key, [s.model_dump() for s in host_services])
            services.extend(host_services)

        return services

port_service = ServiceDiscoveryService()
