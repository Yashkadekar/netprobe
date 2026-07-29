from typing import List, Dict, Any

class AIPostureEvaluator:
    def calculate_posture_scores(self, devices: List[Dict[str, Any]], services: List[Dict[str, Any]]) -> Dict[str, Any]:
        num_devices = max(len(devices), 1)
        num_services = len(services)
        
        unencrypted_count = sum(1 for s in services if not s.get("encryption_supported", False))
        
        exposure_score = min(20.0 + (unencrypted_count * 15.0) + (num_services * 2.0), 100.0)
        criticality_score = min(40.0 + (num_devices * 10.0), 100.0)
        segmentation_score = 88.0
        service_exposure_index = round((unencrypted_count / max(num_services, 1)) * 100.0, 2)

        if exposure_score < 30:
            posture_grade = "OPTIMAL (LOW EXPOSURE)"
        elif exposure_score < 60:
            posture_grade = "GOOD (MODERATE RISK)"
        else:
            posture_grade = "NEEDS HARDENING (HIGH EXPOSURE)"

        return {
            "network_exposure_score": round(exposure_score, 1),
            "asset_criticality_score": round(criticality_score, 1),
            "segmentation_score": segmentation_score,
            "service_exposure_index": service_exposure_index,
            "overall_security_posture": posture_grade
        }

posture_evaluator = AIPostureEvaluator()
