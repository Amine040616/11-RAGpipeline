# ─────────────────────────────────────────────────────────────────────────────
# groq_provider.py
#
# Responsibilities:
#   • Real Groq LLM integration
#   • Implements LLMProvider interface
# ─────────────────────────────────────────────────────────────────────────────

from groq import Groq

from config.manager import config_manager
from providers.interfaces.llm_provider import LLMProvider


class GroqProvider(LLMProvider):
    """
    Groq implementation of LLM provider.
    """

    def __init__(self):
        settings = config_manager.settings

        self.client = Groq(api_key=settings.groq_api_key)
        self.model = settings.groq_model

    def generate(self, messages):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
        )

        return response.choices[0].message.content