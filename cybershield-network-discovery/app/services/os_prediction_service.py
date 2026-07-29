from typing import List, Dict, Any
from app.schemas.intelligence import OSPredictionDetail
from app.ai_engine.ml_classifier import ml_classifier

class OSPredictionService:
    async def predict_os_for_assets(self, inventory: List[Dict[str, Any]]) -> List[OSPredictionDetail]:
        results = []
        for idx, item in enumerate(inventory):
            ip = item.get("ip_address", f"192.168.1.{idx+1}")
            banner = item.get("operating_system", "") or "Linux 5.15"
            ttl = 128 if "windows" in banner.lower() else 64
            
            res = ml_classifier.predict_operating_system(ttl=ttl, tcp_window=64240, banner=banner)
            results.append(OSPredictionDetail(
                asset_id=f"INT-OS-{ip.replace('.', '-')}",
                ip_address=ip,
                predicted_os=res["predicted_os"],
                os_family=res["os_family"],
                version_estimate=res["version_estimate"],
                confidence_score=res["confidence_score"],
                evidence_summary=res["evidence_summary"]
            ))
        return results

os_prediction_service = OSPredictionService()
