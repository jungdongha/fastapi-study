from app.services.llm_service import LlmService


class ChatService:
    def __init__(self):
        self.llmService = LlmService()

    def chat(self, message: str) -> str:
        return self.llmService.ask(message)
