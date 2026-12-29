
from openai import OpenAI

from app.core.config import settings


class ChatBot:

    def __init__(self):

        self.llm = OpenAI(
            api_key=settings.groq_api_key,
            base_url="https://api.groq.com/openai/v1",
            timeout=settings.llm_timeout
        )

        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful assistant. "
                    "Your name is Chat Bot. "
                    "Introduce yourself in the first response. "
                    "Give short and helpful answers."
                )
            }
        ]

    def bot(self, message: str) -> str:

        self.messages.append({
            "role": "user",
            "content": message
        })

        try:
            response = self.llm.chat.completions.create(
                model=settings.llm_model,
                messages=self.messages,
                temperature=settings.llm_temperature,
                max_tokens=settings.llm_max_tokens
            )

            response_text = response.choices[0].message.content or ""

            self.messages.append({
                "role": "assistant",
                "content": response_text
            })

            return response_text

        except Exception:
            # Remove the failed user message so history
            # remains consistent.
            self.messages.pop()
            raise
