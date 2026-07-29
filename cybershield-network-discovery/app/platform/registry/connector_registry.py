from typing import Dict, Any
from app.platform.connectors.base_connector import BaseConnector
from app.core.logging import logger

class ConnectorRegistry:
    def __init__(self):
        self._providers: Dict[str, BaseConnector] = {}

    def register_provider(self, name: str, provider_instance: BaseConnector):
        self._providers[name.lower()] = provider_instance
        logger.info(f"[REGISTRY] Registered platform provider: '{name}'")

    def get_provider(self, name: str) -> BaseConnector:
        provider = self._providers.get(name.lower())
        if not provider:
            raise KeyError(f"Provider '{name}' is not registered in ConnectorRegistry.")
        return provider

    def list_providers(self) -> Dict[str, str]:
        return {k: v.__class__.__name__ for k, v in self._providers.items()}

connector_registry = ConnectorRegistry()

# Auto-register default platform providers
from app.platform.providers.ipinfo_provider import ipinfo_provider
from app.platform.providers.abuseipdb_provider import abuseipdb_provider
from app.platform.providers.bgpview_provider import bgpview_provider
from app.platform.providers.rdap_provider import rdap_provider
from app.platform.providers.macvendors_provider import macvendors_provider
from app.platform.providers.cisa_provider import cisa_provider
from app.platform.providers.nvd_provider import nvd_provider
from app.platform.providers.openai_provider import openai_provider

connector_registry.register_provider("ipinfo", ipinfo_provider)
connector_registry.register_provider("abuseipdb", abuseipdb_provider)
connector_registry.register_provider("bgpview", bgpview_provider)
connector_registry.register_provider("rdap", rdap_provider)
connector_registry.register_provider("macvendors", macvendors_provider)
connector_registry.register_provider("cisa", cisa_provider)
connector_registry.register_provider("nvd", nvd_provider)
connector_registry.register_provider("openai", openai_provider)
