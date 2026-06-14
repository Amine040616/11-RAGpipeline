# ─────────────────────────────────────────────────────────────────────────────
# session.py
#
# Responsibilities:
#   • Create SQLAlchemy engine
#   • Provide session factory
#   • Provide dependency-friendly DB session
# ─────────────────────────────────────────────────────────────────────────────

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from config.manager import config_manager

settings = config_manager.settings

engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()