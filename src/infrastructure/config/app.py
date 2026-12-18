from fastapi.applications import FastAPI

from src.infrastructure.config.cors import configure_cors
from src.infrastructure.config.lifespan import lifespan
from src.infrastructure.config.settings import Settings
from src.presentation.routes import health


def create_app(settings: Settings) -> FastAPI:
    app = FastAPI(lifespan=lifespan, title="iris-mnemosia")
    app.state.settings = settings
    app.include_router(health.router)
    configure_cors(app, settings)

    return app
