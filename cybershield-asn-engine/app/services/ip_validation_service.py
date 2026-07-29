import ipaddress
from typing import Tuple
from app.core.exceptions import InvalidIPException, PrivateIPException

class IPValidationService:
    @staticmethod
    def validate_and_parse(ip_str: str) -> Tuple[str, int]:
        ip_str = ip_str.strip()
        try:
            ip_obj = ipaddress.ip_address(ip_str)
        except ValueError:
            raise InvalidIPException(f"'{ip_str}' is not a valid IPv4 or IPv6 address format.")

        if (
            ip_obj.is_private
            or ip_obj.is_loopback
            or ip_obj.is_link_local
            or ip_obj.is_multicast
            or ip_obj.is_reserved
            or ip_obj.is_unspecified
        ):
            raise PrivateIPException(ip_str)

        return str(ip_obj), ip_obj.version

ip_validation_service = IPValidationService()
