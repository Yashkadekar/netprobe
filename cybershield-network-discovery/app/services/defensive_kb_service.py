from typing import List, Optional
from app.schemas.defensive_kb import DefensiveKBTopic

class DefensiveKBService:
    def __init__(self):
        self._kb_topics = [
            DefensiveKBTopic(
                topic_id="KB-ZT-001",
                title="Zero Trust Network Architecture (ZTNA) Design Principles",
                category="ZeroTrust",
                overview="Zero Trust operates on the principle of 'never trust, always verify'. Every request must be authenticated, authorized, and cryptographically encrypted regardless of network location.",
                threats_mitigated=["Lateral Movement", "Credential Theft", "Unauthenticated Internal Access"],
                deployment_patterns=["Identity-Aware Proxies (IAP)", "Software-Defined Perimeters (SDP)", "Micro-segmentation Gateways"],
                hardening_practices=["Enforce Multi-Factor Authentication (MFA) for all ingress points.", "Implement continuous device health attestation before granting application access."]
            ),
            DefensiveKBTopic(
                topic_id="KB-FW-002",
                title="Perimeter & Internal Firewall Rule Hardening Standards",
                category="Firewall",
                overview="Firewall policies define the flow of traffic between distinct trust boundaries. Production firewalls must strictly enforce least-privilege egress and default-deny ingress rules.",
                threats_mitigated=["Unauthorized Remote Ingress", "Exfiltration over Non-Standard Ports", "Command & Control Channels"],
                deployment_patterns=["Dual-Homed DMZ Perimeters", "VLAN Micro-segmentation Rulesets"],
                hardening_practices=["Audit ACL rules bi-annually and remove orphan rules.", "Log all dropped packets with source IP, destination port, and rule ID for SIEM correlation."]
            ),
            DefensiveKBTopic(
                topic_id="KB-WAF-003",
                title="Web Application Firewall (WAF) Deployment & OWASP Top 10 Hardening",
                category="WAF",
                overview="WAFs inspect Layer 7 HTTP/HTTPS traffic to filter malicious payloads targeting web applications.",
                threats_mitigated=["SQL Injection (SQLi)", "Cross-Site Scripting (XSS)", "Cross-Site Request Forgery (CSRF)", "Remote Code Execution"],
                deployment_patterns=["Cloud Anycast WAF Proxy", "Host-integrated Ingress Controller"],
                hardening_practices=["Enable OWASP Core Rule Set (CRS) in strict blocking mode.", "Enforce TLS 1.3 encryption with modern cipher suites."]
            )
        ]

    async def get_all_topics(self, category: Optional[str] = None) -> List[DefensiveKBTopic]:
        if category:
            return [t for t in self._kb_topics if t.category.lower() == category.lower()]
        return self._kb_topics

    async def get_topic_by_id(self, topic_id: str) -> Optional[DefensiveKBTopic]:
        for t in self._kb_topics:
            if t.topic_id.lower() == topic_id.lower():
                return t
        return None

defensive_kb_service = DefensiveKBService()
