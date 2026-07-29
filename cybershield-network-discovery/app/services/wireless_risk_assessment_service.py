from typing import Dict, Any, List

class WirelessRiskAssessmentService:
    def calculate_wireless_risk(self, has_open_networks: bool, mac_filtering_used: bool) -> Dict[str, Any]:
        base_score = 18.0
        if mac_filtering_used:
            base_score += 15.0 # Ineffective access control penalty
        if has_open_networks:
            base_score += 35.0

        if base_score < 30.0:
            grade = "OPTIMAL (LOW RISK)"
        elif base_score < 60.0:
            grade = "MODERATE RISK (NEEDS HARDENING)"
        else:
            grade = "HIGH RISK (UNSECURE WLAN)"

        remediations = [
            "Replace legacy MAC filtering on IoT-SmartBuilding WLAN with WPA3 Enterprise 802.1X or Private Pre-Shared Keys (PPSK).",
            "Enforce Protected Management Frames (PMF / 802.11w) as MANDATORY across all 5GHz and 6GHz BSSIDs.",
            "Verify RADIUS server certificate validation settings on client endpoint configuration profiles.",
            "Schedule quarterly rogue AP sweeps using Cisco Meraki Air Marshal / Aruba RFProtect."
        ]

        return {
            "composite_risk_score": round(base_score, 1),
            "wireless_posture_grade": grade,
            "remediation_actions": remediations
        }

wireless_risk_assessment_service = WirelessRiskAssessmentService()
