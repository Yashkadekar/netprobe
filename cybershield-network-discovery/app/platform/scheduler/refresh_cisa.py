from app.platform.providers.cisa_provider import cisa_provider
from app.core.logging import logger

async def refresh_cisa_kev_job():
    logger.info("[BACKGROUND SCHEDULER] Triggered periodic background refresh for CISA KEV catalog...")
    try:
        catalog = await cisa_provider.get_cisa_kev_catalog()
        logger.info(f"[BACKGROUND SCHEDULER] Successfully refreshed CISA KEV catalog. {len(catalog)} entries cached.")
    except Exception as e:
        logger.error(f"[BACKGROUND SCHEDULER] CISA KEV refresh job failed: {e}")
