from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# config.py -> app/ -> backend/ -> repo root
ROOT_ENV = Path(__file__).resolve().parents[2] / ".env"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ROOT_ENV, extra="ignore")

    openai_api_key: str
    database_url: str
    embedding_model: str = "text-embedding-3-small"
    chat_model: str = "openai:gpt-4o-mini"


settings = Settings()
