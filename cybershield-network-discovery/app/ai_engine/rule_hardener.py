from typing import List, Dict, Any

class AIRuleHardener:
    def generate_hardening_rules(self, services: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        rules = [
            {
                "rule_id": "RULE-DEF-001",
                "target_device": "Perimeter Firewall (Palo Alto / Fortinet)",
                "action": "DENY_BY_DEFAULT",
                "source": "Any / External",
                "destination": "DMZ Web Cluster (Port 80/443)",
                "rationale": "Enforce default-deny inbound posture; restrict traffic to TLS 1.3 encrypted web ports only."
            },
            {
                "rule_id": "RULE-DEF-002",
                "target_device": "Database Cluster Firewall",
                "action": "ALLOW_SPECIFIC",
                "source": "10.0.0.25/32 (App Server)",
                "destination": "10.0.0.10/32 (PostgreSQL Port 5432)",
                "rationale": "Enforce strict micro-segmentation; restrict database ingress solely to authorized app tier."
            }
        ]

        # Add rule if unencrypted HTTP detected
        if any(s.get("port") == 80 for s in services):
            rules.append({
                "rule_id": "RULE-DEF-003",
                "target_device": "Cloudflare / AWS WAF",
                "action": "ENFORCE_HTTPS_REDIRECT",
                "source": "HTTP (Port 80)",
                "destination": "HTTPS (Port 443)",
                "rationale": "Automatically upgrade all HTTP requests to TLS 1.3 encrypted connections."
            })

        return rules

rule_hardener = AIRuleHardener()
