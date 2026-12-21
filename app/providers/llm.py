from openai import OpenAI

from app.core.config import Settings


class LLMProvider:
    """The only place that talks to the openai library."""

    def __init__(self, settings: Settings):
        self.model = settings.LLM_MODEL
        self.client = OpenAI(base_url=settings.LLM_BASE_URL, api_key=settings.LLM_API_KEY.get_secret_value())

    def chat(self, messages: list[dict]) -> str:
        response = self.client.chat.completions.create(model=self.model, messages=messages)
        return response.choices[0].message.content
