from typing import List, Dict, Any
from app.connectors.rtsp_connector import rtsp_connector
from app.connectors.onvif_connector import onvif_connector

class SurveillanceDiscoveryService:
    async def discover_surveillance_services(self, ip_addresses: List[str]) -> List[Dict[str, Any]]:
        results = []
        for ip in ip_addresses:
            rtsp_res = await rtsp_connector.execute_probe(ip)
            onvif_res = await onvif_connector.execute_probe(ip)

            if rtsp_res["rtsp_detected"] or onvif_res["onvif_detected"]:
                results.append({
                    "ip_address": ip,
                    "rtsp_data": rtsp_res,
                    "onvif_data": onvif_res
                })
        return results

surveillance_discovery_service = SurveillanceDiscoveryService()
