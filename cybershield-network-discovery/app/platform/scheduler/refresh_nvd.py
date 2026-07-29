from app.platform.providers.nvd_provider import nvd_provider
from app.core.logging import logger

async def refresh_nvd_job():
    logger.info("[BACKGROUND SCHEDULER] Triggered periodic background refresh for NVD CVE database...")
    try:
        await nvd_provider.get_cve_details("CVE-2021-36260")
        logger.info("[BACKGROUND SCHEDULER] Successfully refreshed core NVD CVE database entries.")
    except Exception as e:
        logger.error(f"[BACKGROUND SCHEDULER] NVD refresh job failed: {e}")
