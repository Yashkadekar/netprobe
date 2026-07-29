import ipaddress
from pydantic import BaseModel, Field, field_validator
from app.core.exceptions import InvalidIPException, PrivateIPException

class IPAnalysisRequest(BaseModel):
    ip_address: str = Field(..., description="Public IPv4 or IPv6 address for ASN intelligence gathering", example="8.8.8.8")
    async_mode: bool = Field(False, description="Run investigation in asynchronous background mode")

    @field_validator("ip_address")
    @classmethod
    def validate_public_ip(cls, v: str) -> str:
        v = v.strip()
        try:
            ip_obj = ipaddress.ip_address(v)
        except ValueError:
            raise InvalidIPException(f"'{v}' is not a valid IPv4 or IPv6 address.")

        if (
            ip_obj.is_private
            or ip_obj.is_loopback
            or ip_obj.is_link_local
            or ip_obj.is_multicast
            or ip_obj.is_reserved
            or ip_obj.is_unspecified
        ):
            raise PrivateIPException(v)

        return str(ip_obj)
