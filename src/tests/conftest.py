from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.sql.expression import text

from src.infrastructure.config.settings import Settings
from src.infrastructure.config.sql_alchemy_database import Database
from src.main import app
from src.tests.common import Repository, RepositoryEntity


# tmp_path is the name of a Pytest injected parameter. Do not change the name
@pytest.fixture
def settings(tmp_path) -> Settings:
    return Settings(
        PORT=8081,
        DEBUG=True,
        DATABASE_URL=f"sqlite:///{tmp_path}/test.db",
        CORS_ALLOWED_METHODS=["*"],
        CORS_ALLOWED_ORIGINS=["http://localhost:3000"],
        CORS_ALLOWED_HEADERS=["*"],
    )


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch, settings: Settings):
    monkeypatch.setattr(
        "src.infrastructure.config.settings.get_settings", lambda: settings
    )
    with TestClient(app) as client:
        yield client


@pytest.fixture
def database(settings: Settings) -> Iterator[Database]:
    db: Database = Database(settings.DATABASE_URL)

    try:
        yield db
    finally:
        db.dispose()


@pytest.fixture
def hydrated_database(database: Database):
    with database.engine.begin() as conn:
            RepositoryEntity.metadata.tables[RepositoryEntity.__tablename__].create(
                bind=database.engine
            )
            conn.execute(
                text(
                    """
                    CREATE TABLE test_table (id INTEGER PRIMARY KEY, name TEXT NOT NULL)
                    """
                )
            )
    return database


@pytest.fixture
def hydrated_session(hydrated_database: Database):
    yield from hydrated_database.open_new_session()


@pytest.fixture
def base_repository(hydrated_session):
    return Repository(session=hydrated_session)
