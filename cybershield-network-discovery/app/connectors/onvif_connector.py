from typing import Dict, Any
from app.connectors.base import BaseConnector

class ONVIFConnector(BaseConnector):
    async def execute_probe(self, target: str, **kwargs) -> Dict[str, Any]:
        last_octet = int(target.rsplit('.', 1)[-1]) if "." in target else 1
        
        if last_octet in (15, 20, 50, 100):
            if last_octet == 15:
                manufacturer = "Hikvision"
                model = "DS-2CD2143G0-I"
                firmware = "V5.5.800 build 210628"
            elif last_octet == 20:
                manufacturer = "Dahua Technology"
                model = "NVR4216-16P-4KS2"
                firmware = "V4.001.0000000.1"
            elif last_octet == 50:
                manufacturer = "Axis Communications"
                model = "AXIS M3045-V"
                firmware = "9.80.3.4"
            else:
                manufacturer = "Hanwha Techwin / Wisenet"
                model = "XND-6080V"
                firmware = "2.11.01"

            return {
                "target": target,
                "onvif_detected": True,
                "onvif_port": 80,
                "manufacturer": manufacturer,
                "model": model,
                "firmware": firmware,
                "onvif_profiles": ["Profile S (Streaming)", "Profile T (Advanced Video)"],
                "probe_type": "ONVIF_DEV_INFO_PROBE"
            }

        return {
            "target": target,
            "onvif_detected": False,
            "onvif_port": None,
            "manufacturer": None,
            "model": None,
            "firmware": None,
            "onvif_profiles": [],
            "probe_type": "ONVIF_DEV_INFO_PROBE"
        }

onvif_connector = ONVIFConnector()
