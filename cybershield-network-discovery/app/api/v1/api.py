from fastapi import APIRouter
from app.api.v1.endpoints import (
    auth, discovery, networks, hosts, devices, services, inventory,
    security, topology, defensive_kb, reports, health, surveillance, wireless, intelligence, gateway, connectors
)

api_router = APIRouter()

api_router.include_router(gateway.router, prefix="", tags=["API Gateway & Orchestration"])
api_router.include_router(connectors.router, prefix="/connectors", tags=["Platform Connectors, Health & Metrics"])
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication & RBAC"])
api_router.include_router(discovery.router, prefix="/discovery", tags=["Discovery Scan Engine"])
api_router.include_router(intelligence.router, prefix="/intelligence", tags=["Module 6: CyberShield AI Intelligence & Risk Analytics Engine"])
api_router.include_router(surveillance.router, prefix="/surveillance", tags=["Module 4: Surveillance & IoT Asset Inventory Engine"])
api_router.include_router(wireless.router, prefix="/wireless", tags=["Module 5: Wireless Infrastructure & Security Assessment Engine"])
api_router.include_router(networks.router, prefix="/networks", tags=["Networks & Subnets"])
api_router.include_router(hosts.router, prefix="/hosts", tags=["Host Discovery"])
api_router.include_router(devices.router, prefix="/devices", tags=["Device Identification"])
api_router.include_router(services.router, prefix="/services", tags=["Service Inventory"])
api_router.include_router(security.router, prefix="/security", tags=["Security Posture & Controls"])
api_router.include_router(topology.router, prefix="/topology", tags=["Topology Graph & Exports"])
api_router.include_router(inventory.router, prefix="/inventory", tags=["Asset Inventory & Delta Tracking"])
api_router.include_router(defensive_kb.router, prefix="/knowledge-base", tags=["Defensive Knowledge Base"])
api_router.include_router(reports.router, prefix="/reports", tags=["Multi-Format Reports (JSON, PDF, CSV, GraphML, Mermaid)"])
api_router.include_router(health.router, prefix="/health", tags=["Health & Readiness Probe"])
