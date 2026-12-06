from functools import lru_cache
from typing import Annotated

from annotated_types import Len
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PORT: int = 8080
    DATABASE_URL: str
    DEBUG: bool
    CORS_ALLOWED_ORIGINS: Annotated[list[str], Len(min_length=1)]
    CORS_ALLOWED_METHODS: Annotated[list[str], Len(min_length=1)]
    CORS_ALLOWED_HEADERS: Annotated[list[str], Len(min_length=1)]

    model_config = SettingsConfigDict(
        env_file=".env", env_ignore_empty=True, env_file_encoding="UTF-8"
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()  # pyright: ignore[reportCallIssue]
