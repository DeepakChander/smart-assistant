from fastapi import APIRouter
from app.schemas.chatbot import ChatRequest

router = APIRouter()


@router.post("/chat")
async def chat(request: ChatRequest):
    # This will be replaced with actual logic
    return {"message": "Command received."}
