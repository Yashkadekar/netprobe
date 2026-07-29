import ipaddress
from typing import Tuple
from app.core.exceptions import InvalidTargetException

class ScopeValidationService:
    @staticmethod
    def validate_target(target: str) -> Tuple[str, str]:
        target = target.strip()
        if target.upper().startswith("AS") and target[2:].isdigit():
            return target.upper(), "ASN"

        try:
            if "/" in target:
                net = ipaddress.ip_network(target, strict=False)
                return str(net), "CIDR"
            else:
                ip = ipaddress.ip_address(target)
                return str(ip), f"IPv{ip.version}"
        except ValueError:
            raise InvalidTargetException(f"Target '{target}' is not a valid IPv4, IPv6, CIDR block, or ASN.")

scope_validation_service = ScopeValidationService()
