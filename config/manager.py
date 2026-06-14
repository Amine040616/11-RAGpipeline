# ─────────────────────────────────────────────────────────────────────────────
# manager.py
#
# Responsibilities:
#   • Create a centralized configuration manager
#   • Instantiate settings once
#   • Expose settings globally
#   • Avoid repeated .env loading
#   • Provide singleton access pattern
#   • Support configuration reloads during testing
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Local Imports ─────────────────────────────────────────────────────────

from config.settings import Settings


# ── 2. Configuration Manager ─────────────────────────────────────────────────

class ConfigurationManager:
    """
    Central configuration manager.
    """

    def __init__(self) -> None:
        self._settings = Settings()

    @property
    def settings(self) -> Settings:
        """
        Returns validated settings.
        """
        return self._settings

    def reload(self) -> None:
        """
        Reload settings from .env.

        Useful for:
        - Integration testing
        - Runtime configuration refresh
        """
        self._settings = Settings()


# ── 3. Singleton Instance ────────────────────────────────────────────────────

config_manager = ConfigurationManager()