import ipaddress
from pydantic import BaseModel, Field, field_validator
from app.core.exceptions import InvalidTargetException, UnauthorizedScopeException

class DiscoveryScanRequest(BaseModel):
    target: str = Field(..., description="Target ASN (e.g. AS15169), CIDR block (e.g. 192.168.1.0/24), or IP address", example="192.168.1.0/24")
    async_mode: bool = Field(False, description="Run scan in async background mode")

    @field_validator("target")
    @classmethod
    def validate_target_scope(cls, v: str) -> str:
        v = v.strip()
        if v.upper().startswith("AS") and v[2:].isdigit():
            return v.upper()
        
        try:
            if "/" in v:
                net = ipaddress.ip_network(v, strict=False)
                return str(net)
            else:
                ip = ipaddress.ip_address(v)
                return str(ip)
        except ValueError:
            raise InvalidTargetException(f"'{v}' is not a valid IPv4, IPv6, CIDR block, or ASN identifier.")
