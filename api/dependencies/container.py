# ─────────────────────────────────────────────────────────────────────────────
# container.py
#
# Responsibilities:
#   • Central dependency injection container
#   • Manage DB sessions and services
# ─────────────────────────────────────────────────────────────────────────────

from database.session import SessionLocal


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()