from typing import Dict, Any
from fastapi import APIRouter
from app.platform.health.connector_health import connector_health_monitor
from app.platform.metrics.connector_metrics import platform_metrics
from app.platform.scheduler.scheduler import background_scheduler

router = APIRouter()

@router.get("/health", response_model=dict)
async def get_connectors_health():
    """
    GET /api/v1/connectors/health
    Returns health status dictionary for all registered API connectors.
    """
    return await connector_health_monitor.get_all_provider_health()

@router.get("/metrics", response_model=dict)
async def get_connectors_metrics():
    """
    GET /api/v1/connectors/metrics
    Returns real-time telemetry metrics (requests, latency, cache hits, failures).
    """
    return platform_metrics.get_metrics()

@router.post("/refresh", response_model=dict)
async def trigger_background_dataset_refresh():
    """
    POST /api/v1/connectors/refresh
    Triggers manual background sync for CISA KEV, NVD CVE database, and MAC Vendor datasets.
    """
    await background_scheduler.run_initial_data_refresh()
    return {"status": "SUCCESS", "message": "Background intelligence dataset sync initiated."}
