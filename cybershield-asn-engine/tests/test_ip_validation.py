import pytest
from app.services.ip_validation_service import ip_validation_service
from app.core.exceptions import InvalidIPException, PrivateIPException

def test_valid_public_ipv4():
    ip, ver = ip_validation_service.validate_and_parse("8.8.8.8")
    assert ip == "8.8.8.8"
    assert ver == 4

def test_valid_public_ipv6():
    ip, ver = ip_validation_service.validate_and_parse("2001:4860:4860::8888")
    assert ip == "2001:4860:4860::8888"
    assert ver == 6

def test_reject_private_ipv4():
    with pytest.raises(PrivateIPException):
        ip_validation_service.validate_and_parse("192.168.1.1")

    with pytest.raises(PrivateIPException):
        ip_validation_service.validate_and_parse("10.0.0.5")

def test_reject_loopback():
    with pytest.raises(PrivateIPException):
        ip_validation_service.validate_and_parse("127.0.0.1")

    with pytest.raises(PrivateIPException):
        ip_validation_service.validate_and_parse("::1")

def test_reject_invalid_format():
    with pytest.raises(InvalidIPException):
        ip_validation_service.validate_and_parse("invalid_ip_string")

    with pytest.raises(InvalidIPException):
        ip_validation_service.validate_and_parse("999.999.999.999")
