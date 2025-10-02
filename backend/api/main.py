from fastapi import FastAPI
from .routes import chat, retrieve

app = FastAPI(title="VlaamsAI Backend")

app.include_router(chat.router, prefix="/chat")
app.include_router(retrieve.router, prefix="/retrieve")
