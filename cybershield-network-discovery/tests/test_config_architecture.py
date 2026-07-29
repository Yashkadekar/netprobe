import pytest
from app.core.config import settings, Settings
from app.platform.config import platform_config
from app.platform.startup import initialize_environment_and_secrets
from app.platform.health.connector_health import connector_health_monitor

@pytest.mark.asyncio
async def test_single_settings_instance():
    # Verify platform_config and settings refer to the EXACT SAME object instance
    assert settings is platform_config

@pytest.mark.asyncio
async def test_env_loading_and_reload():
    # Set mock key on settings
    settings.ABUSEIPDB_API_KEY = "test_abuse_key_12345"
    settings.IPINFO_API_KEY = "test_ipinfo_key_67890"

    health = await connector_health_monitor.get_all_provider_health()
    assert health["abuseipdb"]["status"] == "healthy"
    assert health["abuseipdb"]["mode"] == "authenticated"
    assert health["ipinfo"]["status"] == "healthy"
    assert health["ipinfo"]["mode"] == "authenticated"

@pytest.mark.asyncio
async def test_unconfigured_modes():
    settings.ABUSEIPDB_API_KEY = None
    settings.NVD_API_KEY = None
    settings.MACVENDORS_API_KEY = None

    health = await connector_health_monitor.get_all_provider_health()
    assert health["abuseipdb"]["status"] == "warning"
    assert health["abuseipdb"]["mode"] == "unconfigured"
    assert health["nvd"]["status"] == "healthy"
    assert health["nvd"]["mode"] == "anonymous"
    assert health["macvendors"]["status"] == "healthy"
    assert health["macvendors"]["mode"] == "public"

@pytest.mark.asyncio
async def test_startup_diagnostics_execution():
    initialize_environment_and_secrets()
    assert settings.PROJECT_NAME is not None
