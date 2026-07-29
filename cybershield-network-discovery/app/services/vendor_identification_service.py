from typing import Dict, Any

class VendorIdentificationService:
    def identify_vendor_and_model(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        onvif = raw_data.get("onvif_data", {})
        vendor = onvif.get("manufacturer") or "Generic Surveillance Vendor"
        model = onvif.get("model") or "Cam-Series-100"
        firmware = onvif.get("firmware") or "V1.0.0"

        return {
            "vendor": vendor,
            "model": model,
            "firmware_version": firmware,
            "serial_number": f"SN-{vendor[:3].upper()}-994821"
        }

vendor_identification_service = VendorIdentificationService()
