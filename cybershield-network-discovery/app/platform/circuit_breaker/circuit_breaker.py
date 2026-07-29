import time
from enum import Enum
from app.platform.connectors.exceptions import CircuitOpenException
from app.core.logging import logger

class CircuitState(Enum):
    CLOSED = "CLOSED"      # Normal operation
    OPEN = "OPEN"          # Provider failing; reject calls
    HALF_OPEN = "HALF_OPEN"# Testing recovery

class CircuitBreaker:
    def __init__(self, name: str, max_failures: int = 3, reset_timeout: int = 300):
        self.name = name
        self.max_failures = max_failures
        self.reset_timeout = reset_timeout
        self.failure_count = 0
        self.state = CircuitState.CLOSED
        self.last_state_change = time.time()

    def can_execute(self) -> bool:
        now = time.time()
        if self.state == CircuitState.OPEN:
            if now - self.last_state_change > self.reset_timeout:
                self.state = CircuitState.HALF_OPEN
                self.last_state_change = now
                logger.info(f"[CIRCUIT BREAKER] '{self.name}' entering HALF_OPEN probe state.")
                return True
            return False
        return True

    def record_success(self):
        if self.state != CircuitState.CLOSED:
            logger.info(f"[CIRCUIT BREAKER] '{self.name}' recovered to CLOSED state.")
        self.failure_count = 0
        self.state = CircuitState.CLOSED

    def record_failure(self):
        self.failure_count += 1
        logger.warning(f"[CIRCUIT BREAKER] '{self.name}' recorded failure {self.failure_count}/{self.max_failures}.")
        if self.failure_count >= self.max_failures:
            self.state = CircuitState.OPEN
            self.last_state_change = time.time()
            logger.error(f"[CIRCUIT BREAKER] '{self.name}' OPENED due to repeated failures! Pausing requests for {self.reset_timeout}s.")

circuit_breaker_registry = {}

def get_circuit_breaker(provider_name: str) -> CircuitBreaker:
    if provider_name not in circuit_breaker_registry:
        circuit_breaker_registry[provider_name] = CircuitBreaker(provider_name)
    return circuit_breaker_registry[provider_name]
