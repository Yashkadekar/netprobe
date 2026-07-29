from typing import List
from app.schemas.wireless import WirelessClientDetail

class WirelessClientService:
    async def get_wireless_client_inventory(self, target: str) -> List[WirelessClientDetail]:
        return [
            WirelessClientDetail(
                client_id="WCLI-001",
                device_name="Corp-Laptop-MacBookPro16",
                mac_address="F4:D4:88:A1:B2:C3",
                ip_address="192.168.1.150",
                vendor="Apple Inc.",
                assigned_ap_id="AP-CORP-01",
                vlan_assignment=10,
                connection_status="CONNECTED",
                session_duration_minutes=120
            ),
            WirelessClientDetail(
                client_id="WCLI-002",
                device_name="Corp-Mobile-iPhone15",
                mac_address="AC:BC:32:44:55:66",
                ip_address="192.168.1.151",
                vendor="Apple Inc.",
                assigned_ap_id="AP-CORP-01",
                vlan_assignment=10,
                connection_status="CONNECTED",
                session_duration_minutes=45
            ),
            WirelessClientDetail(
                client_id="WCLI-003",
                device_name="Guest-Android-GalaxyS24",
                mac_address="88:C9:D0:11:22:33",
                ip_address="172.16.50.12",
                vendor="Samsung Electronics",
                assigned_ap_id="AP-CORP-02",
                vlan_assignment=50,
                connection_status="CONNECTED",
                session_duration_minutes=30
            ),
            WirelessClientDetail(
                client_id="WCLI-004",
                device_name="IoT-Thermostat-Ecobee",
                mac_address="70:EE:50:99:88:77",
                ip_address="10.0.40.25",
                vendor="Ecobee Inc.",
                assigned_ap_id="AP-CORP-02",
                vlan_assignment=40,
                connection_status="CONNECTED",
                session_duration_minutes=1440
            )
        ]

wireless_client_service = WirelessClientService()
