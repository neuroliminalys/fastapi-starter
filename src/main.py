from fastapi import FastAPI

from src.infrastructure.config.cors import configure_cors
from src.infrastructure.config.lifespan import lifespan
from src.infrastructure.config.settings import get_settings
from src.presentation.routes import health

settings = get_settings()

app = FastAPI(lifespan=lifespan, title="iris-mnemosia")

app.include_router(health.router)
configure_cors(app, settings)
