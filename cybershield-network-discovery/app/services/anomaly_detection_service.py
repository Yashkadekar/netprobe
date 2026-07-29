from typing import List, Dict, Any
from app.schemas.intelligence import AnomalyFindingDetail
from app.ai_engine.anomaly_detector import anomaly_detector

class AnomalyDetectionService:
    async def analyze_anomalies(self, inventory: List[Dict[str, Any]]) -> List[AnomalyFindingDetail]:
        raw_anomalies = anomaly_detector.detect_anomalies(inventory)
        return [
            AnomalyFindingDetail(
                anomaly_id=a["anomaly_id"],
                affected_asset=a["affected_asset"],
                anomaly_type=a["anomaly_type"],
                severity=a["severity"],
                anomaly_score=a["anomaly_score"],
                description=a["description"]
            )
            for a in raw_anomalies
        ]

anomaly_detection_service = AnomalyDetectionService()
