import pytest
from unittest.mock import AsyncMock, patch

from app.platform.config import platform_config
from app.platform.startup import initialize_environment_and_secrets
from app.platform.connectors.exceptions import CircuitOpenException
from app.platform.circuit_breaker.circuit_breaker import CircuitBreaker, CircuitState
from app.platform.metrics.connector_metrics import platform_metrics
from app.platform.registry.connector_registry import connector_registry

from app.platform.providers.ipinfo_provider import ipinfo_provider
from app.platform.providers.abuseipdb_provider import abuseipdb_provider
from app.platform.providers.bgpview_provider import bgpview_provider
from app.platform.providers.rdap_provider import rdap_provider
from app.platform.providers.macvendors_provider import macvendors_provider
from app.platform.providers.cisa_provider import cisa_provider
from app.platform.providers.nvd_provider import nvd_provider
from app.platform.providers.openai_provider import openai_provider

from app.platform.services.ip_intelligence_service import ip_intelligence_service
from app.platform.services.threat_intelligence_service import threat_intelligence_service
from app.platform.services.vendor_intelligence_service import vendor_intelligence_service
from app.platform.services.cve_intelligence_service import cve_intelligence_service
from app.platform.services.ai_summary_service import ai_summary_service

@pytest.mark.asyncio
async def test_startup_initialization():
    initialize_environment_and_secrets()
    assert platform_config.PROJECT_NAME is not None

@pytest.mark.asyncio
async def test_connector_registry():
    prov = connector_registry.get_provider("ipinfo")
    assert prov is not None
    assert "ipinfo" in connector_registry.list_providers()

@pytest.mark.asyncio
async def test_ipinfo_provider():
    res = await ipinfo_provider.get_ip_details("8.8.8.8")
    assert res.ip == "8.8.8.8"
    assert res.country is not None

@pytest.mark.asyncio
async def test_abuseipdb_provider():
    res = await abuseipdb_provider.check_reputation("1.1.1.1")
    assert res["ip"] == "1.1.1.1"
    assert "abuse_confidence_score" in res

@pytest.mark.asyncio
async def test_bgpview_provider():
    res = await bgpview_provider.get_asn_details("AS15169")
    assert res.asn == "AS15169"
    assert len(res.allocated_prefixes) > 0

@pytest.mark.asyncio
async def test_rdap_provider():
    res = await rdap_provider.get_whois("8.8.8.8")
    assert "handle" in res

@pytest.mark.asyncio
async def test_macvendors_provider():
    res = await macvendors_provider.get_mac_vendor("BC:A4:E1:11:22:33")
    assert res.vendor_name is not None
    assert len(res.vendor_name) > 0

@pytest.mark.asyncio
async def test_cisa_provider():
    kev = await cisa_provider.get_cisa_kev_catalog()
    assert len(kev) > 0
    res = await cisa_provider.check_cve_in_kev("CVE-2021-36260")
    assert res["is_known_exploited"] is True

@pytest.mark.asyncio
async def test_nvd_provider():
    cve = await nvd_provider.get_cve_details("CVE-2021-36260")
    assert cve.cve_id == "CVE-2021-36260"
    assert cve.cvss_score >= 9.0

@pytest.mark.asyncio
async def test_openai_provider():
    res = await openai_provider.generate_completion("Synthesize Executive summary.")
    assert len(res) > 10

@pytest.mark.asyncio
async def test_ip_intelligence_service_orchestrator():
    profile = await ip_intelligence_service.lookup("8.8.8.8")
    assert profile.ip == "8.8.8.8"
    assert profile.country is not None
    assert profile.source is not None

@pytest.mark.asyncio
async def test_threat_intelligence_service():
    threat = await threat_intelligence_service.check_ip_threat("8.8.8.8")
    assert threat.target == "8.8.8.8"
    assert threat.threat_level in ("LOW", "MEDIUM", "HIGH", "CRITICAL")

@pytest.mark.asyncio
async def test_vendor_intelligence_service():
    vendor = await vendor_intelligence_service.lookup_mac("70:69:79:11:22:33")
    assert vendor.vendor_name is not None
    assert len(vendor.vendor_name) > 0

@pytest.mark.asyncio
async def test_cve_intelligence_service():
    cves = await cve_intelligence_service.check_device_vulnerabilities("Hikvision", "DS-2CD")
    assert len(cves) > 0
    assert cves[0].is_known_exploited is True

@pytest.mark.asyncio
async def test_circuit_breaker():
    cb = CircuitBreaker("test_provider", max_failures=2, reset_timeout=300)
    assert cb.can_execute() is True
    cb.record_failure()
    cb.record_failure()
    assert cb.state == CircuitState.OPEN
    assert cb.can_execute() is False

@pytest.mark.asyncio
async def test_connector_metrics():
    platform_metrics.record_request("ipinfo", latency_ms=45.2, success=True)
    m = platform_metrics.get_metrics()
    assert "ipinfo" in m
    assert m["ipinfo"]["total_requests"] >= 1
