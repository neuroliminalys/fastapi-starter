import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi.applications import FastAPI

from src.infrastructure.config.settings import get_settings
from src.infrastructure.config.sql_alchemy_database import Database

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    # STARTUP
    settings = get_settings()
    database: Database = Database(settings.DATABASE_URL)
    database.test_database()
    app.state.database = database
    try:
        yield
    finally:
        database.dispose()
    # SHUTDOWN
