from app.platform.providers.macvendors_provider import macvendors_provider
from app.core.logging import logger

async def refresh_vendor_db_job():
    logger.info("[BACKGROUND SCHEDULER] Triggered periodic background refresh for MAC Vendor OUI database...")
    try:
        await macvendors_provider.get_mac_vendor("BC:A4:E1:00:00:00")
        logger.info("[BACKGROUND SCHEDULER] MAC Vendor OUI database refreshed.")
    except Exception as e:
        logger.error(f"[BACKGROUND SCHEDULER] MAC Vendor DB refresh job failed: {e}")
