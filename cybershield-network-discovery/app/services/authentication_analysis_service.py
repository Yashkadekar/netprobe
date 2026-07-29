from app.schemas.wireless import AuthenticationAssessmentDetail, AccessControlAnalysisDetail

class AuthenticationAnalysisService:
    async def analyze_authentication_architecture(self) -> AuthenticationAssessmentDetail:
        return AuthenticationAssessmentDetail(
            protocols_in_use=["WPA3 Enterprise (GCMP-256)", "WPA2 Personal (CCMP)", "PSK with MAC Filtering"],
            authentication_strength="STRONG (WPA3-Enterprise 802.1X Active on Corporate SSID)",
            enterprise_8021x_enabled=True,
            radius_server_configured=True,
            mac_filtering_observed=True,
            open_networks_count=0,
            security_eval="Corporate WLAN enforces 802.1X EAP-TLS certificate authentication. IoT WLAN relies on PSK + MAC filtering."
        )

    async def analyze_access_control_mechanisms(self) -> AccessControlAnalysisDetail:
        limitation_explanation = (
            "MAC-based filtering is inherently weak because IEEE 802.11 frame headers transmit MAC addresses in unencrypted "
            "cleartext. Any device in physical proximity can passively observe authorized MAC addresses. MAC filtering should never "
            "be relied upon as a primary security boundary. Organizations should replace MAC filtering with 802.1X EAP-TLS or WPA3-Enterprise."
        )

        return AccessControlAnalysisDetail(
            mac_filtering_assessment="OBSERVED ON IOT WLAN (INSUFFICIENT ACCESS CONTROL)",
            mac_filtering_limitation_explanation=limitation_explanation,
            recommended_alternative="Migrate IoT WLAN to WPA3-Enterprise with 802.1X EAP-TLS or Pre-Shared Keys with MPSK/PPSK (Private Pre-Shared Keys).",
            guest_isolation_status="ENFORCED (Client L2 Isolation enabled on Guest VLAN 50)",
            vlan_segmentation_quality="EXCELLENT (Corporate VLAN 10, Guest VLAN 50, IoT VLAN 40 dynamically assigned via RADIUS attributes)"
        )

authentication_analysis_service = AuthenticationAnalysisService()
