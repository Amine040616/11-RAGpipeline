# ─────────────────────────────────────────────────────────────────────────────
# base.py
#
# Responsibilities:
#   • Define SQLAlchemy Base class
#   • Shared ORM metadata container
# ─────────────────────────────────────────────────────────────────────────────

from sqlalchemy.orm import declarative_base

Base = declarative_base()