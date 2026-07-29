import time
from typing import Dict, Any

class ConnectorMetricsCollector:
    def __init__(self):
        self._stats: Dict[str, Dict[str, Any]] = {}

    def _init_provider(self, provider: str):
        if provider not in self._stats:
            self._stats[provider] = {
                "total_requests": 0,
                "successful_requests": 0,
                "failed_requests": 0,
                "total_latency_ms": 0.0,
                "average_latency_ms": 0.0,
                "cache_hits": 0,
                "cache_misses": 0,
                "rate_limit_events": 0,
            }

    def record_request(self, provider: str, latency_ms: float, success: bool, cache_hit: bool = False, rate_limited: bool = False):
        self._init_provider(provider)
        p = self._stats[provider]
        
        if cache_hit:
            p["cache_hits"] += 1
            return

        p["cache_misses"] += 1
        p["total_requests"] += 1
        p["total_latency_ms"] += latency_ms
        p["average_latency_ms"] = round(p["total_latency_ms"] / p["total_requests"], 2)

        if success:
            p["successful_requests"] += 1
        else:
            p["failed_requests"] += 1

        if rate_limited:
            p["rate_limit_events"] += 1

    def get_metrics(self) -> Dict[str, Any]:
        return self._stats

platform_metrics = ConnectorMetricsCollector()
