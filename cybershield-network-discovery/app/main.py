from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging import setup_logging, logger
from app.core.database import init_db
from app.core.redis import cache_manager
from app.api.v1.api import api_router

from app.platform.startup import initialize_environment_and_secrets
from app.platform.scheduler.scheduler import background_scheduler

@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    initialize_environment_and_secrets()
    logger.info("Initializing CyberShield AI - Enterprise Platform Engine...")
    await init_db()
    logger.info("Database tables initialized.")
    await cache_manager.init_redis()
    await background_scheduler.run_initial_data_refresh()
    yield
    logger.info("Shutting down CyberShield Enterprise Platform Engine.")

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=(
        "Production-ready Network Discovery & Asset Inventory Engine backend microservice built with FastAPI, "
        "PostgreSQL, Redis, Celery, and REST APIs. Decoupled microservice architecture designed for defensive "
        "asset management and integration into the CyberShield AI platform."
    ),
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# CORS Configuration
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/", include_in_schema=False)
async def root():
    return {
        "message": f"Welcome to {settings.PROJECT_NAME}",
        "docs": "/docs",
        "health": f"{settings.API_V1_STR}/health"
    }
