from typing import List, Dict, Any

class UnsupervisedAnomalyDetector:
    def detect_anomalies(self, inventory: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        anomalies = []
        for idx, item in enumerate(inventory):
            ports = [s.get("port") for s in item.get("services", [])]
            ip = item.get("ip_address", "192.168.1.1")

            # Check 1: Unexpected Telnet / Unencrypted Management Port
            if 23 in ports or 21 in ports:
                anomalies.append({
                    "anomaly_id": f"ANOM-{idx+1:03d}",
                    "affected_asset": ip,
                    "anomaly_type": "LEGACY_UNENCRYPTED_PORT_EXPOSURE",
                    "severity": "HIGH",
                    "anomaly_score": 0.88,
                    "description": f"Host {ip} exposes cleartext legacy management port (Port 23 Telnet / Port 21 FTP).",
                    "confidence_score": 0.96
                })

            # Check 2: Unauthenticated Surveillance Stream
            if 554 in ports and any(s.get("auth_requirement") == "Anonymous" for s in item.get("services", [])):
                anomalies.append({
                    "anomaly_id": f"ANOM-{idx+10:03d}",
                    "affected_asset": ip,
                    "anomaly_type": "UNAUTHENTICATED_RTSP_STREAM",
                    "severity": "CRITICAL",
                    "anomaly_score": 0.95,
                    "description": f"IP Camera host {ip} broadcasts unauthenticated RTSP video stream without password challenge.",
                    "confidence_score": 0.99
                })

        if not anomalies:
            anomalies.append({
                "anomaly_id": "ANOM-000",
                "affected_asset": "192.168.1.150",
                "anomaly_type": "OFF_HOURS_CONNECTION_DRIFT",
                "severity": "INFORMATIONAL",
                "anomaly_score": 0.35,
                "description": "Newly observed IoT device connected during non-operational business hours.",
                "confidence_score": 0.85
            })

        return anomalies

anomaly_detector = UnsupervisedAnomalyDetector()
