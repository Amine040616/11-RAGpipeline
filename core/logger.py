# ─────────────────────────────────────────────────────────────────────────────
# logger.py
#
# Responsibilities:
#   • Configure Loguru logger
#   • Handle log formatting
#   • Provide file + console logging
#   • Central logging system for entire application
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Imports ──────────────────────────────────────────────────────────────

import sys
from loguru import logger

from config.manager import config_manager
from core.paths import path_manager


# ── 2. Logger Configuration ──────────────────────────────────────────────────

def setup_logger():
    """
    Configure global logger.
    """

    settings = config_manager.settings

    logger.remove()

    # Console logging
    logger.add(
        sys.stdout,
        level=settings.log_level,
        format="<green>{time}</green> | <level>{level}</level> | <level>{message}</level>",
    )

    # File logging
    logger.add(
        settings.log_file,
        rotation="10 MB",
        retention="30 days",
        level=settings.log_level,
        format="{time} | {level} | {message}",
    )

    logger.info("Logger initialized successfully")


# Initialize immediately
setup_logger()