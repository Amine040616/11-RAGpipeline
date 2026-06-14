# ─────────────────────────────────────────────────────────────────────────────
# dependencies.py
#
# Responsibilities:
#   • Provide FastAPI dependency injection helpers
#   • Expose cached configuration
#   • Provide reusable services injection points
# ─────────────────────────────────────────────────────────────────────────────

from functools import lru_cache
from config.manager import config_manager


# ── 1. Settings Dependency ───────────────────────────────────────────────────

@lru_cache
def get_settings():
    """
    Cached settings provider for FastAPI dependency injection.
    """
    return config_manager.settings