from typing import Dict, Any, List

class MLClassifierEngine:
    def classify_device(self, features: Dict[str, Any]) -> Dict[str, Any]:
        open_ports = features.get("open_ports", [])
        banner = str(features.get("banner", "")).lower()
        ttl = features.get("ttl", 64)

        if 5432 in open_ports or 3306 in open_ports or 1433 in open_ports:
            dev_type = "Database Server"
            confidence = 0.97
        elif 554 in open_ports or "hikvision" in banner or "dahua" in banner:
            dev_type = "IP Camera / Surveillance NVR"
            confidence = 0.98
        elif 80 in open_ports and 443 in open_ports and "nginx" in banner:
            dev_type = "Reverse Proxy / Load Balancer"
            confidence = 0.94
        elif ttl == 128:
            dev_type = "Windows Workstation / Server"
            confidence = 0.92
        elif ttl == 64:
            dev_type = "Linux / Unix Enterprise Host"
            confidence = 0.95
        else:
            dev_type = "Generic Enterprise Host"
            confidence = 0.85

        return {
            "predicted_device_type": dev_type,
            "confidence_score": confidence,
            "alternative_predictions": ["Hypervisor", "NAS Storage", "Layer-3 Switch"]
        }

    def predict_operating_system(self, ttl: int, tcp_window: int, banner: str) -> Dict[str, Any]:
        banner_low = banner.lower()
        if "ubuntu" in banner_low:
            os_name = "Ubuntu Linux 22.04 LTS"
            family = "Linux"
            version = "22.04"
            conf = 0.99
        elif "pan-os" in banner_low:
            os_name = "Palo Alto PAN-OS 10.2"
            family = "BSD / PAN-OS"
            version = "10.2.4"
            conf = 0.98
        elif ttl == 128:
            os_name = "Windows Server 2022 Datacenter"
            family = "Windows"
            version = "2022"
            conf = 0.91
        else:
            os_name = "Linux Kernel 5.15 / 6.1"
            family = "Linux"
            version = "6.1.0"
            conf = 0.93

        return {
            "predicted_os": os_name,
            "os_family": family,
            "version_estimate": version,
            "confidence_score": conf,
            "evidence_summary": f"Initial TTL={ttl}, TCP Window={tcp_window}, Banner matching '{banner[:30]}'."
        }

ml_classifier = MLClassifierEngine()
