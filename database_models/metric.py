# ─────────────────────────────────────────────────────────────────────────────
# metric.py
#
# Responsibilities:
#   • Store system evaluation metrics
#   • Support monitoring dashboard
# ─────────────────────────────────────────────────────────────────────────────

from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from database.base import Base


class Metric(Base):
    __tablename__ = "metrics"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, index=True)

    value = Column(Float)

    category = Column(String)  # retrieval / generation / system

    created_at = Column(DateTime, default=datetime.utcnow)