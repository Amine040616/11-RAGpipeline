# ─────────────────────────────────────────────────────────────────────────────
# llm_service.py
#
# Responsibilities:
#   • Call Groq LLM (llama-3.3-70b-versatile)
#   • Centralized LLM abstraction
# ─────────────────────────────────────────────────────────────────────────────


from groq import Groq
from config.manager import config_manager


class LLMService:

    def __init__(self):

        settings = config_manager.settings

        self.client = Groq(
            api_key=settings.groq_api_key
        )

        self.model = settings.groq_model

    def generate(self, prompt: str) -> str:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
        )

        return response.choices[0].message.content