import asyncio
from app.tasks.celery_app import celery_app
from app.core.database import AsyncSessionLocal
from app.services.report_service import report_orchestrator

@celery_app.task(name="tasks.run_async_investigation")
def run_async_investigation(ip_address: str, job_id: str):
    """
    Celery task to run full 10-module intelligence gathering in background worker process.
    """
    async def _async_run():
        async with AsyncSessionLocal() as session:
            report = await report_orchestrator.generate_full_report(ip_address, session, job_id=job_id)
            return report.model_dump()

    return asyncio.run(_async_run())
