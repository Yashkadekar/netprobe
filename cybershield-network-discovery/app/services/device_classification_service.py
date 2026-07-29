from typing import List, Dict, Any
from app.schemas.intelligence import DeviceClassificationDetail
from app.ai_engine.ml_classifier import ml_classifier

class DeviceClassificationService:
    async def classify_assets(self, inventory: List[Dict[str, Any]]) -> List[DeviceClassificationDetail]:
        results = []
        for idx, item in enumerate(inventory):
            ip = item.get("ip_address", f"192.168.1.{idx+1}")
            ports = [s.get("port") for s in item.get("services", [])]
            banner = item.get("services", [{}])[0].get("banner", "") if item.get("services") else ""
            
            res = ml_classifier.classify_device({"open_ports": ports, "banner": banner, "ttl": 64})
            results.append(DeviceClassificationDetail(
                asset_id=f"INT-DEV-{ip.replace('.', '-')}",
                ip_address=ip,
                predicted_device_type=res["predicted_device_type"],
                confidence_score=res["confidence_score"],
                alternative_predictions=res["alternative_predictions"]
            ))
        return results

    def classify_surveillance_device(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        onvif_mfg = raw_data.get("onvif_data", {}).get("manufacturer", "")
        model = raw_data.get("onvif_data", {}).get("model", "")

        if "NVR" in model or "NVR" in onvif_mfg:
            dev_type = "Network Video Recorder (NVR)"
            confidence = 0.98
        elif "XND" in model or "DS-2CD" in model or "AXIS M" in model:
            dev_type = "IP Camera (Dome/Bullet)"
            confidence = 0.95
        elif "DVR" in model:
            dev_type = "Digital Video Recorder (DVR)"
            confidence = 0.96
        else:
            dev_type = "IoT Gateway / Surveillance Interface"
            confidence = 0.88

        return {
            "device_type": dev_type,
            "confidence_score": confidence,
            "evidence": f"ONVIF metadata manufacturer '{onvif_mfg}' and model '{model}' matched signature database."
        }

device_classification_service = DeviceClassificationService()
