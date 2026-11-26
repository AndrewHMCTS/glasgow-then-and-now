from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://thenandnow:thenandnow@db:5432/thenandnow"
    maptiler_key: str = ""
    mapillary_token: str = ""
    anthropic_api_key: str = ""
    chat_model: str = "claude-haiku-5-5"
    chat_max_tool_rounds: int = 6
    user_agent: str = "ThenAndNowMap/0.1 (open-source historic street map; local development)"


@lru_cache
def get_settings() -> Settings:
    return Settings()
