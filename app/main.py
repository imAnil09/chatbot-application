
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.services.chatbot import ChatBot


app = FastAPI(
    title="ChatBot API",
    description="AI chatbot powered by Groq",
    version="1.0.0"
)


# Temporary single-instance chatbot.
chatbot = ChatBot()


class ChatRequest(BaseModel):

    message: str = Field(
        min_length=1,
        max_length=4000
    )


@app.get("/")
def home():

    return {
        "message": "ChatBot API is running!"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    try:

        response = chatbot.bot(request.message)

        return {
            "response": response
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Unable to generate a response. Please try again."
        )
