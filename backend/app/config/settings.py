from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )

    APP_NAME: str = "FinAgent OS API"
    VERSION: str = "0.1.0"

    HOST: str = "0.0.0.0"
    PORT: int = 8000

    SECRET_KEY: str = "supersecret"

    DATABASE_URL: str = "postgresql://postgres:postgres@postgres:5432/finagent"

    REDIS_URL: str = "redis://redis:6379"


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()