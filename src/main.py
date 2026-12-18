from src.infrastructure.config.app import create_app
from src.infrastructure.config.cors import configure_cors
from src.infrastructure.config.settings import get_settings
from src.presentation.routes import health

settings = get_settings()

app = create_app(settings)
