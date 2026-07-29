import pytest
from app.services.scope_validation_service import scope_validation_service
from app.core.exceptions import InvalidTargetException

def test_valid_cidr_target():
    target, t_type = scope_validation_service.validate_target("192.168.1.0/24")
    assert target == "192.168.1.0/24"
    assert t_type == "CIDR"

def test_valid_asn_target():
    target, t_type = scope_validation_service.validate_target("AS15169")
    assert target == "AS15169"
    assert t_type == "ASN"

def test_valid_ip_target():
    target, t_type = scope_validation_service.validate_target("10.0.0.1")
    assert target == "10.0.0.1"
    assert t_type == "IPv4"

def test_invalid_target_format():
    with pytest.raises(InvalidTargetException):
        scope_validation_service.validate_target("invalid_target_string")
