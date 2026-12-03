from fastapi import FastAPI

from src.infrastructure.config.lifespan import lifespan
from src.presentation.routes import health

app = FastAPI(lifespan=lifespan, title="iris-mnemosia")

app.include_router(health.router)
