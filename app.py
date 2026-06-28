from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid

from assistant import process_message

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://elecgad-frontend.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


@app.get("/")
def home():
    return {
        "message": "AI Electronics Purchase Assistant Backend Running!"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    session_id = request.session_id

    if session_id is None:
        session_id = str(uuid.uuid4())

    reply = process_message(
        session_id,
        request.message
    )

    return {
        "session_id": session_id,
        "reply": reply
    }