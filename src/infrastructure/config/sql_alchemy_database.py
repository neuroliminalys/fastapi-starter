import logging
from collections.abc import Generator, Iterator
from sqlite3 import Connection as SQLiteConnection

from fastapi import Request
from sqlalchemy import Engine, create_engine, event, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from sqlalchemy.schema import MetaData

logger = logging.getLogger(__name__)

naming_convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class DatabaseModel(DeclarativeBase):
    metadata = MetaData(naming_convention=naming_convention)


class Database:
    engine: Engine
    new_session: sessionmaker[Session]

    def __init__(self, database_url: str) -> None:
        self.engine = create_engine(database_url)
        event.listen(self.engine, "connect", self.configure_connection)
        logger.debug("Successfully created database engine")
        self.new_session = sessionmaker(bind=self.engine, expire_on_commit=False)
        logger.debug("Successfully created session factory")

    @staticmethod
    def configure_connection(db_connection, _connection_record) -> None:
        # if instance of SQLite3 connection
        if isinstance(db_connection, SQLiteConnection):
            cursor = db_connection.cursor()
            try:
                cursor.execute("PRAGMA foreign_keys=ON;")
            finally:
                cursor.close()

    def test_database(self) -> None:
        with self.engine.connect() as connection:
            result = connection.execute(text("SELECT 1")).scalar_one()
            if result != 1:
                raise RuntimeError(f"Database test returned {result}")

    def open_new_session(self) -> Generator[Session]:
        with self.new_session() as session:
            try:
                logger.debug(f"Opening new session with id {id(session)}")
                yield session
                session.commit()
                logger.debug("Committed changes to database")
            except Exception:
                session.rollback()
                logger.exception("An exception happened, the database session has been rolled back")
                raise
            finally:
                logger.debug(f"Closed session with id {id(session)}")

    def dispose(self) -> None:
        self.engine.dispose()


def open_new_session(request: Request) -> Iterator[Session]:
    database: Database = request.app.state.database
    yield from database.open_new_session()
