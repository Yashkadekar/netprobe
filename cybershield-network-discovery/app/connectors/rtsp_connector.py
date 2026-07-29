from typing import Dict, Any
from app.connectors.base import BaseConnector

class RTSPConnector(BaseConnector):
    async def execute_probe(self, target: str, **kwargs) -> Dict[str, Any]:
        last_octet = int(target.rsplit('.', 1)[-1]) if "." in target else 1
        
        is_surveillance = last_octet in (15, 20, 50, 100)
        if is_surveillance:
            if last_octet == 15:
                banner = "RTSP/1.0 200 OK (Server: Hikvision RTSP Server v2.0)"
                ports = [554, 80, 8000]
                auth = "Digest / Basic Auth Required"
            elif last_octet == 20:
                banner = "RTSP/1.0 200 OK (Server: Dahua RTSP Server v1.4)"
                ports = [554, 80, 37777]
                auth = "Digest Auth Required"
            elif last_octet == 50:
                banner = "RTSP/1.0 200 OK (Server: AXIS RTSP Server 5.50)"
                ports = [554, 80, 443, 8080]
                auth = "Digest Auth Required"
            else:
                banner = "RTSP/1.0 200 OK (Server: Generic IP Camera RTSP)"
                ports = [554, 80]
                auth = "Anonymous / Digest"
            
            return {
                "target": target,
                "rtsp_detected": True,
                "rtsp_port": 554,
                "rtsp_banner": banner,
                "open_surveillance_ports": ports,
                "auth_requirement": auth,
                "probe_type": "RTSP_PROTOCOL_PROBE"
            }

        return {
            "target": target,
            "rtsp_detected": False,
            "rtsp_port": None,
            "rtsp_banner": None,
            "open_surveillance_ports": [],
            "auth_requirement": "N/A",
            "probe_type": "RTSP_PROTOCOL_PROBE"
        }

rtsp_connector = RTSPConnector()
