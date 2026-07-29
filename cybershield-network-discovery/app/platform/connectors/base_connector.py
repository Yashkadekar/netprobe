import time
import asyncio
import httpx
from typing import Optional, Dict, Any
from app.platform.circuit_breaker.circuit_breaker import get_circuit_breaker
from app.platform.metrics.connector_metrics import platform_metrics
from app.platform.connectors.exceptions import (
    ConnectorException, ProviderUnavailable, AuthenticationFailed,
    RateLimitExceeded, TimeoutException, InvalidResponse, CircuitOpenException
)
from app.core.logging import logger

class BaseConnector:
    def __init__(self, provider_name: str, timeout_seconds: float = 10.0, max_retries: int = 3):
        self.provider_name = provider_name
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self.circuit_breaker = get_circuit_breaker(provider_name)

    async def _execute_http_request(
        self,
        url: str,
        method: str = "GET",
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        json_body: Optional[Any] = None
    ) -> Dict[str, Any]:
        if not self.circuit_breaker.can_execute():
            raise CircuitOpenException(f"Circuit breaker OPEN for provider '{self.provider_name}'. Call rejected.")

        start_time = time.time()
        last_exception = None

        for attempt in range(1, self.max_retries + 1):
            try:
                async with httpx.AsyncClient(timeout=self.timeout_seconds, follow_redirects=True) as client:
                    response = await client.request(
                        method=method,
                        url=url,
                        headers=headers,
                        params=params,
                        json=json_body
                    )
                    latency = (time.time() - start_time) * 1000

                    if response.status_code == 429:
                        retry_after = int(response.headers.get("Retry-After", 60))
                        platform_metrics.record_request(self.provider_name, latency, success=False, rate_limited=True)
                        raise RateLimitExceeded(f"Provider '{self.provider_name}' rate limit exceeded.", retry_after=retry_after)

                    if response.status_code in (401, 403):
                        platform_metrics.record_request(self.provider_name, latency, success=False)
                        raise AuthenticationFailed(f"Provider '{self.provider_name}' authentication failed (HTTP {response.status_code}).")

                    if response.status_code >= 500:
                        raise ProviderUnavailable(f"Provider '{self.provider_name}' server error (HTTP {response.status_code}).")

                    response.raise_for_status()
                    data = response.json()

                    self.circuit_breaker.record_success()
                    platform_metrics.record_request(self.provider_name, latency, success=True)
                    return data

            except (httpx.TimeoutException, TimeoutException) as e:
                last_exception = TimeoutException(f"Provider '{self.provider_name}' request timed out.")
                logger.warning(f"[{self.provider_name}] Timeout attempt {attempt}/{self.max_retries}")
            except (httpx.NetworkError, ProviderUnavailable) as e:
                last_exception = ProviderUnavailable(f"Provider '{self.provider_name}' network error: {e}")
                logger.warning(f"[{self.provider_name}] Network error attempt {attempt}/{self.max_retries}: {e}")
            except (AuthenticationFailed, RateLimitExceeded):
                raise
            except Exception as e:
                last_exception = InvalidResponse(f"Provider '{self.provider_name}' returned invalid response: {e}")
                logger.warning(f"[{self.provider_name}] Exception attempt {attempt}/{self.max_retries}: {e}")

            # Exponential Backoff with Jitter
            await asyncio.sleep(0.2 * (2 ** (attempt - 1)))

        self.circuit_breaker.record_failure()
        latency = (time.time() - start_time) * 1000
        platform_metrics.record_request(self.provider_name, latency, success=False)
        raise last_exception or ConnectorException(f"Provider '{self.provider_name}' failed after {self.max_retries} retries.")
