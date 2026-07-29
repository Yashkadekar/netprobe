import os
from pathlib import Path
from typing import List, Optional
from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Compute absolute path to .env at project root
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
ENV_FILE_PATH = ROOT_DIR / ".env"

class Settings(BaseSettings):
    PROJECT_NAME: str = "CyberShield AI Enterprise Platform"
    VERSION: str = "2.0.0"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # Security & RBAC
    SECRET_KEY: str = "super-secret-enterprise-key-cybershield"
    JWT_SECRET: str = "super-secret-enterprise-key-cybershield"
    JWT_ALGORITHM: str = "HS256"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["*"]

    # Database & Cache
    DATABASE_URL: str = "sqlite+aiosqlite:///./cybershield_platform.db"
    REDIS_URL: str = "redis://localhost:6379/0"
    CACHE_ENABLED: bool = True
    CACHE_TTL_SECONDS: int = 86400

    # Celery & Limits
    CELERY_BROKER_URL: str = "redis://localhost:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/2"
    MAX_HOSTS_PER_SCAN: int = 256
    RATE_LIMIT_PER_MINUTE: int = 60

    # External API Keys (Empty placeholders by default)
    IPINFO_API_KEY: Optional[str] = None
    ABUSEIPDB_API_KEY: Optional[str] = None
    MACVENDORS_API_KEY: Optional[str] = None
    NVD_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    LLM_PROVIDER: str = "openai"

    # Dynamic Cache TTLs (Seconds)
    CACHE_TTL_ASN: int = 86400        # 24 hours
    CACHE_TTL_RDAP: int = 86400       # 24 hours
    CACHE_TTL_ABUSEIPDB: int = 3600   # 1 hour
    CACHE_TTL_MACVENDOR: int = 2592000 # 30 days
    CACHE_TTL_NVD: int = 86400        # 24 hours
    CACHE_TTL_CISA: int = 43200       # 12 hours

    # Circuit Breaker Configuration
    CIRCUIT_BREAKER_MAX_FAILURES: int = 3
    CIRCUIT_BREAKER_RESET_TIMEOUT: int = 300 # 5 minutes

    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE_PATH),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    @field_validator("IPINFO_API_KEY", "ABUSEIPDB_API_KEY", "MACVENDORS_API_KEY", "NVD_API_KEY", "OPENAI_API_KEY", mode="before")
    @classmethod
    def sanitize_api_keys(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return None
        if isinstance(v, str):
            cleaned = v.strip().strip("'\"")
            return cleaned if len(cleaned) > 0 else None
        return v

    def reload_from_env(self):
        """Re-reads environment variables and .env file values dynamically into the current settings instance."""
        new_settings = Settings()
        for field in self.model_fields.keys():
            val = getattr(new_settings, field)
            # Fallback to os.environ if model loaded None but OS environment has it set
            if val is None and field in os.environ and os.environ[field].strip():
                val = os.environ[field].strip().strip("'\"")
            setattr(self, field, val)

# Single Canonical Settings Instance
settings = Settings()
