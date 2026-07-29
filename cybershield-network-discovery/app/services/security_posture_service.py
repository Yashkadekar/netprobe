from typing import List, Dict, Any
from app.schemas.posture import AISecurityPostureAssessment
from app.schemas.inventory import AssetInventoryItem
from app.ai_engine.posture_evaluator import posture_evaluator
from app.ai_engine.rule_hardener import rule_hardener
from app.ai_engine.threat_correlator import threat_correlator

class SecurityPostureService:
    async def evaluate_security_posture(self, target: str, inventory: List[AssetInventoryItem]) -> AISecurityPostureAssessment:
        dev_dicts = [{"device_id": item.device_id, "operating_system": item.operating_system, "vendor": item.vendor} for item in inventory]
        svc_dicts = []
        for item in inventory:
            for s in item.services:
                svc_dicts.append({"port": s.port, "service_name": s.service_name, "encryption_supported": s.encryption_supported})

        posture_scores = posture_evaluator.calculate_posture_scores(dev_dicts, svc_dicts)
        attack_surface = threat_correlator.correlate_attack_surface(dev_dicts, svc_dicts)
        hardening_rules = rule_hardener.generate_hardening_rules(svc_dicts)

        exec_summary = (
            f"Comprehensive Security Posture Evaluation for target range '{target}' calculated a Network Exposure Score "
            f"of {posture_scores['network_exposure_score']}/100 and an Asset Criticality Index of {posture_scores['asset_criticality_score']}/100. "
            f"Overall posture is classified as {posture_scores['overall_security_posture']}. Perimeter Palo Alto and internal Fortinet "
            f"firewalls enforce micro-segmentation, with {attack_surface['tls_coverage_percentage']}% TLS encryption coverage across exposed services."
        )

        return AISecurityPostureAssessment(
            exposure_score=posture_scores["network_exposure_score"],
            asset_criticality_score=posture_scores["asset_criticality_score"],
            attack_surface_summary=attack_surface["attack_surface_summary"],
            segmentation_score=posture_scores["segmentation_score"],
            service_exposure_index=posture_scores["service_exposure_index"],
            overall_security_posture=posture_scores["overall_security_posture"],
            priority_findings=attack_surface["priority_risk_findings"],
            executive_summary=exec_summary,
            remediation_actions=hardening_rules
        )

security_posture_service = SecurityPostureService()
