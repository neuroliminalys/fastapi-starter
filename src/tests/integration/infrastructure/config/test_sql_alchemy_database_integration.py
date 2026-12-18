from contextlib import contextmanager
from unittest.mock import Mock

import pytest
from sqlalchemy.engine import Engine
from sqlalchemy.orm.session import Session
from sqlalchemy.sql.expression import text

from src.infrastructure.config.sql_alchemy_database import Database


def test_sqlalchemy_database_init(database: Database):
    assert isinstance(database.engine, Engine)

    for session in database.open_new_session():
        assert isinstance(session, Session)
        assert session.get_bind() is database.engine


def test_sqlalchemy_database_foreign_keys(database: Database):
    for session in database.open_new_session():
        assert session.execute(text("PRAGMA foreign_keys")).scalar_one() == 1


def test_database_connection(database: Database):
    database.test_database()


def test_is_committing(hydrated_database: Database):
    test_value = "Test committing"
    stmt = text("INSERT INTO test_table (name) VALUES (:name)")
    with contextmanager(hydrated_database.open_new_session)() as session:
        session.execute(stmt, {"name": test_value})

    with hydrated_database.engine.connect() as conn:
        assert (
            conn.execute(text("SELECT name FROM test_table")).scalar_one() == test_value
        )


def test_is_rollbacking(hydrated_database: Database):
    test_value = "Test rollback"
    stmt = text("INSERT INTO test_table (name) VALUES (:name)")
    with (
        pytest.raises(ValueError, match="Some exception"),
        contextmanager(hydrated_database.open_new_session)() as session,
    ):
        session.execute(stmt, {"name": test_value})
        raise ValueError("Some exception")

    with hydrated_database.engine.connect() as conn:
        assert conn.execute(text("SELECT COUNT(*) FROM test_table")).scalar_one() == 0


def test_session_closes(database: Database, monkeypatch):
    with contextmanager(database.open_new_session)() as session:
        close = Mock(wraps=session.close)
        monkeypatch.setattr(session, "close", close)

        close.assert_not_called()
    close.assert_called_once_with()
