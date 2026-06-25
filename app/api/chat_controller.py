from app.models.chat_response import ChatResponse
from app.models.chat import ChatRequest
from app.services.chat_service import ChatService
from fastapi.routing import APIRouter

router = APIRouter()
service = ChatService()


@router.post("/chat")
def chat(request: ChatRequest) -> ChatResponse:
    answer = service.chat(request.message)
    return ChatResponse(answer=answer)
