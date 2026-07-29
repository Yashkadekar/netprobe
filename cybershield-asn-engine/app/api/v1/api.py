from fastapi import APIRouter
from app.api.v1.endpoints import auth, asn, isp, report, history, cache, health

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(asn.router, prefix="/asn", tags=["ASN Resolution & Analysis"])
api_router.include_router(isp.router, prefix="/isp", tags=["ISP Profiles"])
api_router.include_router(report.router, prefix="/report", tags=["Report Generation (JSON & PDF)"])
api_router.include_router(history.router, prefix="/history", tags=["Investigation History"])
api_router.include_router(cache.router, prefix="/cache", tags=["Cache Management"])
api_router.include_router(health.router, prefix="/health", tags=["Health & Readiness Check"])
