import asyncio
from app.platform.scheduler.refresh_cisa import refresh_cisa_kev_job
from app.platform.scheduler.refresh_nvd import refresh_nvd_job
from app.platform.scheduler.refresh_vendor_db import refresh_vendor_db_job
from app.core.logging import logger

class BackgroundSchedulerManager:
    def __init__(self):
        self.is_running = False

    async def run_initial_data_refresh(self):
        logger.info("[SCHEDULER] Executing initial platform intelligence dataset sync...")
        await refresh_cisa_kev_job()
        await refresh_nvd_job()
        await refresh_vendor_db_job()

background_scheduler = BackgroundSchedulerManager()
