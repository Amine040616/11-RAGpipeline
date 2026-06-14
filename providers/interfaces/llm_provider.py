# ─────────────────────────────────────────────────────────────────────────────
# llm_provider.py
#
# Responsibilities:
#   • Define LLM provider interface
#   • Standardize chat generation across providers
# ─────────────────────────────────────────────────────────────────────────────

from abc import ABC, abstractmethod
from typing import List, Dict, Any


class LLMProvider(ABC):
    """
    Abstract interface for all LLM providers.
    """

    @abstractmethod
    def generate(self, messages: List[Dict[str, Any]]) -> str:
        """
        Generate response from LLM.

        Args:
            messages: chat-style input messages

        Returns:
            Generated text response
        """
        pass