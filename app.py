# ─────────────────────────────────────────────────────────────────────────────
# app.py
#
# Responsibilities:
#   • Create FastAPI application
#   • Initialize lifecycle hooks
#   • Run startup checks
#   • Configure API entrypoint
#   • Serve as application bootstrap
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Imports ──────────────────────────────────────────────────────────────

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes.evaluation import router as eval_router
from api.routes.health import router as health_router
from api.routes.ingest import router as ingest_router
from api.routes.query import router as query_router
from core.startup_checks import run_startup_checks
from core.logger import setup_logger
from core.paths import path_manager
from config.manager import config_manager
from database.base import Base
from database.session import engine

# Import models so SQLAlchemy registers all tables before create_all.
import database_models.chunk  # noqa: F401
import database_models.document  # noqa: F401
import database_models.embedding_cache  # noqa: F401
import database_models.metric  # noqa: F401
import database_models.query  # noqa: F401
import database_models.vector_mapping  # noqa: F401


# ── 2. Initialize App ───────────────────────────────────────────────────────

app = FastAPI(
    title=config_manager.settings.app_name,
    version=config_manager.settings.app_version,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ingest_router, prefix="/api/v1/ingest")
app.include_router(query_router, prefix="/api/v1/query")
#app.include_router(health_router, prefix="/api/v1/health")
app.include_router(eval_router, prefix="/api/v1/evaluation")


# ── 3. Startup Event ─────────────────────────────────────────────────────────

@app.on_event("startup")
def startup_event():
    """
    Application startup lifecycle.
    """

    setup_logger()
    path_manager.ensure_directories()
    Base.metadata.create_all(bind=engine)
    run_startup_checks()


# ── 4. Health Check Endpoint ─────────────────────────────────────────────────

@app.get("/api/v1/health")
def health():
    """
    Simple health check endpoint.
    """

    return {
        "status": "ok",
        "environment": config_manager.settings.environment,
        "version": config_manager.settings.app_version,
    }
