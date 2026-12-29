"""All settings live here. No other file reads environment variables."""


from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ROOT_DIR / ".env", extra="ignore")
    app_name: str
    database_url: str 
    debug: bool = False

@lru_cache
def get_settings() -> Settings:
    return Settings()