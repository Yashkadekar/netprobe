from typing import List, Dict, Any
from app.connectors.wlc_connector import wlc_connector
from app.schemas.wireless import AccessPointDetail, WirelessControllerDetail, WirelessNetworkDetail

class WirelessDiscoveryService:
    async def discover_infrastructure(self, target: str) -> Dict[str, Any]:
        probe_res = await wlc_connector.execute_probe(target)

        controllers = [
            WirelessControllerDetail(
                controller_id=c["controller_id"],
                name=c["name"],
                ip_address=c["ip_address"],
                vendor=c["vendor"],
                model=c["model"],
                firmware_version=c["firmware_version"],
                active_ap_count=c["active_ap_count"]
            )
            for c in probe_res["controllers"]
        ]

        aps = [
            AccessPointDetail(
                ap_id=ap["ap_id"],
                name=ap["name"],
                mac_address=ap["mac_address"],
                ip_address=ap["ip_address"],
                vendor=ap["vendor"],
                model=ap["model"],
                firmware_version=ap["firmware"],
                wlc_association=controllers[0].name if controllers else "Standalone",
                assigned_clients_count=ap["assigned_clients_count"],
                confidence_score=0.97
            )
            for ap in probe_res["access_points"]
        ]

        networks = [
            WirelessNetworkDetail(
                ssid="Corp-Internal-WPA3",
                bssid="00:18:0A:4F:99:01",
                frequency_band="5GHz / 6GHz",
                channel=36,
                encryption_method="WPA3 Enterprise (GCMP-256)",
                auth_method="802.1X EAP-TLS Certificate Authentication",
                signal_strength_dbm=-52,
                is_broadcast=True
            ),
            WirelessNetworkDetail(
                ssid="Guest-Portal-WPA2",
                bssid="00:18:0A:4F:99:02",
                frequency_band="2.4GHz / 5GHz",
                channel=6,
                encryption_method="WPA2 Personal (CCMP)",
                auth_method="Captive Portal Login",
                signal_strength_dbm=-61,
                is_broadcast=True
            ),
            WirelessNetworkDetail(
                ssid="IoT-SmartBuilding",
                bssid="00:0B:86:11:22:34",
                frequency_band="2.4GHz",
                channel=11,
                encryption_method="WPA2 Personal (PSK)",
                auth_method="Pre-Shared Key with MAC Filtering",
                signal_strength_dbm=-58,
                is_broadcast=False
            )
        ]

        return {
            "controllers": controllers,
            "access_points": aps,
            "networks": networks
        }

wireless_discovery_service = WirelessDiscoveryService()
