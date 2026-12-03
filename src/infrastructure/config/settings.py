

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    SERVER_PORT: str = "8000"

    model_config = SettingsConfigDict(
        env_file="/.env", env_ignore_empty=True, env_file_encoding="UTF-8"
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()