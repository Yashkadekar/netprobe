import asyncio
from app.tasks.celery_app import celery_app
from app.core.database import AsyncSessionLocal
from app.services.discovery_orchestrator import discovery_orchestrator

@celery_app.task(name="tasks.run_async_discovery")
def run_async_discovery(target: str, job_id: str):
    """
    Celery task to run background discovery scan in worker process.
    """
    async def _async_run():
        async with AsyncSessionLocal() as session:
            report = await discovery_orchestrator.run_discovery_pipeline(target, session, job_id=job_id)
            return report.model_dump()

    return asyncio.run(_async_run())
