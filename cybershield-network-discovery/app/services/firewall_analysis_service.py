from typing import List
from app.schemas.service import ExposedService
from app.schemas.posture import FirewallAnalysisResult
from app.ai_engine.rule_hardener import rule_hardener

class FirewallAnalysisService:
    async def analyze_firewall_posture(self, services: List[ExposedService]) -> FirewallAnalysisResult:
        open_ports = [s.port for s in services]
        accessible = [f"Port {s.port} ({s.service_name})" for s in services]
        restricted = ["Port 21 (FTP)", "Port 23 (Telnet)", "Port 135/445 (SMB/RPC Ingress)", "Port 1433 (MSSQL Direct Ingress)"]

        hardening_recommendations = [
            "Enforce default-deny inbound posture on perimeter PA-3200 gateway.",
            "Restrict database access on Port 5432 strictly to 10.0.0.25/32 (App Server).",
            "Enable automated drop logs for unauthorized ICMP sweep attempts across DMZ.",
            "Schedule quarterly automated rule cleanup to prune inactive legacy ACLs."
        ]

        return FirewallAnalysisResult(
            filtering_characteristics="Stateful Packet Inspection (SPI) with App-ID Layer 7 Policy Enforcement",
            accessible_services=accessible,
            restricted_services=restricted,
            segmentation_boundaries=["Perimeter DMZ Boundary", "Database Micro-segmentation Zone", "User LAN Boundary"],
            default_response_behavior="ICMP Host Unreachable / Silent TCP RST Drop",
            hardening_recommendations=hardening_recommendations
        )

firewall_analysis_service = FirewallAnalysisService()
