# ─────────────────────────────────────────────────────────────────────────────
# base_loader.py
#
# Responsibilities:
#   • Standard interface for all loaders
# ─────────────────────────────────────────────────────────────────────────────

from abc import ABC, abstractmethod


class BaseLoader(ABC):

    @abstractmethod
    def load(self, source: str) -> str:
        pass