from fastapi import FastAPI
from app.api.v1.endpoints.chatbot import router as chatbot_router

app = FastAPI(
    title="Smart Business Assistant",
    version="0.1.0"
)

app.include_router(chatbot_router, prefix="/api/v1")
