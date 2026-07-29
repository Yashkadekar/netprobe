from typing import Dict, Any
from app.core.config import settings
from app.platform.circuit_breaker.circuit_breaker import get_circuit_breaker

class ConnectorHealthMonitor:
    async def get_all_provider_health(self) -> Dict[str, Dict[str, str]]:
        """
        Returns structured health status dictionary for all registered platform API connectors
        based exclusively on the single canonical settings instance.
        """
        providers = ["ipinfo", "abuseipdb", "bgpview", "rdap", "macvendors", "cisa", "nvd", "openai"]
        health_status: Dict[str, Dict[str, str]] = {}

        for p in providers:
            cb = get_circuit_breaker(p)
            if cb.state.value == "OPEN":
                health_status[p] = {"status": "error", "mode": "circuit_open"}
                continue

            if p == "ipinfo":
                mode = "authenticated" if (settings.IPINFO_API_KEY and len(settings.IPINFO_API_KEY.strip()) > 0) else "public"
                health_status[p] = {"status": "healthy", "mode": mode}

            elif p == "abuseipdb":
                if settings.ABUSEIPDB_API_KEY and len(settings.ABUSEIPDB_API_KEY.strip()) > 0:
                    health_status[p] = {"status": "healthy", "mode": "authenticated"}
                else:
                    health_status[p] = {"status": "warning", "mode": "unconfigured"}

            elif p == "macvendors":
                mode = "authenticated" if (settings.MACVENDORS_API_KEY and len(settings.MACVENDORS_API_KEY.strip()) > 0) else "public"
                health_status[p] = {"status": "healthy", "mode": mode}

            elif p == "nvd":
                mode = "authenticated" if (settings.NVD_API_KEY and len(settings.NVD_API_KEY.strip()) > 0) else "anonymous"
                health_status[p] = {"status": "healthy", "mode": mode}

            elif p == "openai":
                mode = "authenticated" if (settings.OPENAI_API_KEY and len(settings.OPENAI_API_KEY.strip()) > 0) else "rule_based"
                health_status[p] = {"status": "healthy", "mode": mode}

            else:
                # bgpview, rdap, cisa are public APIs
                health_status[p] = {"status": "healthy", "mode": "public"}

        return health_status

connector_health_monitor = ConnectorHealthMonitor()
