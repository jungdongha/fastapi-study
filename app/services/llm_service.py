from app.core.config import HF_TOKEN
from openai import OpenAI


class LlmService:
    def __init__(self):
        self.client = OpenAI(
            base_url="https://router.huggingface.co/v1", api_key=HF_TOKEN
        )

    def ask(self, message: str) -> str:
        response = self.client.chat.completions.create(
            model="Qwen/Qwen3-8B",
            messages=[{"role": "user", "content": message}],
        )
        return response.choices[0].message.content
