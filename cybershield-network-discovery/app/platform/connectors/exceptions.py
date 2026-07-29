class ConnectorException(Exception):
    """Base exception for all platform connectors."""
    pass

class ProviderUnavailable(ConnectorException):
    """Raised when an external API provider is unreachable or down."""
    pass

class AuthenticationFailed(ConnectorException):
    """Raised when an API key is invalid or unauthorized (HTTP 401/403)."""
    pass

class RateLimitExceeded(ConnectorException):
    """Raised when provider rate limits are exceeded (HTTP 429)."""
    def __init__(self, message: str, retry_after: int = 60):
        super().__init__(message)
        self.retry_after = retry_after

class TimeoutException(ConnectorException):
    """Raised when an HTTP request times out."""
    pass

class InvalidResponse(ConnectorException):
    """Raised when provider returns an unparseable payload."""
    pass

class CircuitOpenException(ConnectorException):
    """Raised when a circuit breaker is open for a provider."""
    pass
