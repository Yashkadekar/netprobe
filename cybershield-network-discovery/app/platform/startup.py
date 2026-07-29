import os
import shutil
from pathlib import Path
from app.core.config import settings
from app.core.logging import logger

def initialize_environment_and_secrets():
    root_dir = Path(__file__).resolve().parent.parent.parent
    env_path = root_dir / ".env"
    example_path = root_dir / ".env.example"

    if not env_path.exists() and example_path.exists():
        try:
            shutil.copy(example_path, env_path)
            logger.info("[STARTUP] Created .env from .env.example. Please populate your API keys before running production workloads.")
        except Exception as e:
            logger.warning(f"[STARTUP] Could not auto-copy .env.example to .env: {e}")

    # Dynamically reload environment variables into the single canonical settings instance
    settings.reload_from_env()

    # Temporary Tracing & Debug Logging (Only reports True/False, never secrets)
    logger.info("[DEBUG CONFIG TRACE] ---------------------------------------------")
    logger.info(f"[DEBUG CONFIG TRACE] Root .env Path: {env_path} (Exists: {env_path.exists()})")
    logger.info(f"[DEBUG CONFIG TRACE] OS Env ABUSEIPDB_API_KEY Present: {bool(os.environ.get('ABUSEIPDB_API_KEY'))}")
    logger.info(f"[DEBUG CONFIG TRACE] OS Env IPINFO_API_KEY Present: {bool(os.environ.get('IPINFO_API_KEY'))}")
    logger.info(f"[DEBUG CONFIG TRACE] OS Env OPENAI_API_KEY Present: {bool(os.environ.get('OPENAI_API_KEY'))}")
    logger.info(f"[DEBUG CONFIG TRACE] Settings ABUSEIPDB_API_KEY Loaded: {bool(settings.ABUSEIPDB_API_KEY)}")
    logger.info(f"[DEBUG CONFIG TRACE] Settings IPINFO_API_KEY Loaded: {bool(settings.IPINFO_API_KEY)}")
    logger.info(f"[DEBUG CONFIG TRACE] Settings OPENAI_API_KEY Loaded: {bool(settings.OPENAI_API_KEY)}")
    logger.info("[DEBUG CONFIG TRACE] ---------------------------------------------")

    # Enhanced Startup Diagnostics
    logger.info("==================================================================")
    logger.info("       CYBERSHIELD AI ENTERPRISE PLATFORM STARTUP DIAGNOSTICS      ")
    logger.info("==================================================================")
    logger.info(f" ✓ Database Engine: {'Loaded' if settings.DATABASE_URL else 'Missing'}")
    logger.info(f" ✓ Redis Caching: {'Loaded' if settings.REDIS_URL else 'Missing'}")
    logger.info(f" ✓ JWT Security: {'Loaded' if settings.SECRET_KEY else 'Missing'}")
    
    key_diagnostics = [
        ("IPInfo API", settings.IPINFO_API_KEY, "Authenticated Mode", "Public / Unauthenticated Mode"),
        ("AbuseIPDB API", settings.ABUSEIPDB_API_KEY, "Authenticated Mode", "Unconfigured Mode"),
        ("MAC Vendors API", settings.MACVENDORS_API_KEY, "Authenticated Mode", "Public Mode"),
        ("NVD CVE API", settings.NVD_API_KEY, "Authenticated Mode", "Anonymous Mode"),
        ("OpenAI LLM API", settings.OPENAI_API_KEY, "Authenticated Mode", "Rule-Based Synthesis Mode"),
    ]

    for name, key, auth_msg, anon_msg in key_diagnostics:
        if key and len(key.strip()) > 0:
            logger.info(f" ✓ {name}: Loaded ({auth_msg})")
        else:
            logger.info(f" ⚠ {name}: {anon_msg}")

    logger.info("==================================================================")
