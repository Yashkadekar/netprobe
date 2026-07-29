from typing import List, Dict, Any
from app.schemas.surveillance import VulnerabilityDetail, AISurveillanceAnalysis

class RiskAssessmentService:
    def calculate_composite_risk(self, vulns: List[VulnerabilityDetail], findings: List[str]) -> Dict[str, Any]:
        has_critical_cve = any(v.severity_cvss >= 9.0 for v in vulns)
        has_high_cve = any(v.severity_cvss >= 7.0 for v in vulns)
        
        if has_critical_cve:
            rating = "CRITICAL"
            score = 92.5
        elif has_high_cve:
            rating = "HIGH"
            score = 75.0
        elif len(findings) > 1:
            rating = "MEDIUM"
            score = 45.0
        else:
            rating = "LOW"
            score = 15.0

        return {"risk_rating": rating, "composite_risk_score": score}

    def generate_ai_analysis(self, target: str, device_count: int, critical_count: int) -> AISurveillanceAnalysis:
        if device_count == 0:
            return AISurveillanceAnalysis(
                device_classification_summary="No surveillance assets identified",
                deployment_role="None",
                confidence_score=1.0,
                executive_summary=f"Surveillance & IoT audit for target '{target}' discovered 0 active devices.",
                remediation_recommendations=["No remediation actions required."]
            )

        exec_summary = (
            f"Authorized Surveillance & IoT Asset Inventory Audit for range '{target}' discovered {device_count} "
            f"active surveillance assets. Security analysis identified {critical_count} "
            f"vulnerability advisory correlations. "
            f"Firmware updates and network micro-segmentation recommended."
        )

        remediations = [
            "Apply vendor firmware updates across discovered IoT devices.",
            "Disable cleartext video streaming and require Digest authentication.",
            "Place IoT devices into isolated VLAN with default-deny outbound ACLs.",
            "Enforce HTTPS TLS encryption on device web management interfaces."
        ]

        return AISurveillanceAnalysis(
            device_classification_summary="Surveillance Video Infrastructure",
            deployment_role="Physical Security & Access Control",
            confidence_score=0.95,
            executive_summary=exec_summary,
            remediation_recommendations=remediations
        )

risk_assessment_service = RiskAssessmentService()
