from contextlib import contextmanager
from unittest.mock import Mock, patch

import pytest
from sqlalchemy.orm.session import Session
from sqlalchemy.sql.expression import text

from src.infrastructure.config.sql_alchemy_database import Database, open_new_session


def test_database_unexpected_result(database: Database):
    with patch.object(database.engine, "connect") as mock_connect:
        connection = mock_connect.return_value.__enter__.return_value

        connection.execute.return_value.scalar_one.return_value = 0

        with pytest.raises(RuntimeError, match="Database test returned 0"):
            database.test_database()


def test_database_dispose(database: Database):
    with patch.object(database.engine, "dispose") as mock_dispose:
        database.dispose()
        mock_dispose.assert_called_once_with()


def test_open_new_session(database: Database):
    request = Mock()
    request.app.state.database = database

    with contextmanager(open_new_session)(request) as session:
        assert isinstance(session, Session)
        assert session.execute(text("SELECT 1")).scalar_one() == 1
