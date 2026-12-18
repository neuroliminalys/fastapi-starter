from src.infrastructure.config.app import create_app
from src.infrastructure.config.settings import get_settings

settings = get_settings()

app = create_app(settings)
