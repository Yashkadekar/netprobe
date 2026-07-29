import pytest
from app.services.ai_service import ai_service

@pytest.mark.asyncio
async def test_ai_risk_trusted_asn():
    res = await ai_service.evaluate_risk("8.8.8.8", 15169, "Google Cloud Platform")
    assert res.isp_risk_score < 30
    assert "Trusted" in res.trust_level
    assert res.threat_indicators["spam_history"]["detected"] is False

@pytest.mark.asyncio
async def test_ai_risk_suspicious_asn():
    res = await ai_service.evaluate_risk("45.142.120.10", 7000, "Suspicious Host ISP")
    assert res.isp_risk_score > 60
    assert "High Risk" in res.trust_level
    assert res.threat_indicators["botnet_activity"]["detected"] is True
