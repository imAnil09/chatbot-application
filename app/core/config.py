
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application settings
    app_name: str = "ChatBot"
    app_env: str = "development"
    debug: bool = True

    # LLM configuration
    groq_api_key: str
    llm_model: str = "openai/gpt-oss-20b"
    llm_temperature: float = 0.7
    llm_max_tokens: int = 1024
    llm_timeout: int = 30

    # Conversation settings
    max_conversation_messages: int = 20
    max_input_tokens: int = 2000

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


settings = Settings()
