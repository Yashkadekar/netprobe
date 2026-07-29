import pytest
from app.services.asn_service import asn_service

@pytest.mark.asyncio
async def test_resolve_google_asn():
    res = await asn_service.resolve_asn("8.8.8.8")
    assert res.asn_number == 15169
    assert "Google" in res.organization
    assert res.registry in ["ARIN", "RIPE NCC"]
    assert res.provenance.confidence_score > 0.9

@pytest.mark.asyncio
async def test_resolve_cloudflare_asn():
    res = await asn_service.resolve_asn("1.1.1.1")
    assert res.asn_number == 13335
    assert "Cloudflare" in res.organization
