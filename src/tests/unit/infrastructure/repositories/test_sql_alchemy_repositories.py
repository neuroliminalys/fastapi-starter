from sqlalchemy.orm.session import Session
from sqlalchemy.sql.expression import text

from src.infrastructure.repositories.sql_alchemy_repository import SQLAlchemyRepository
from src.tests.common import RepositoryEntity

value: RepositoryEntity = RepositoryEntity(name="Hello world!")


def test_repository_insert(
    hydrated_session: Session, base_repository: SQLAlchemyRepository
):
    result = base_repository.insert(payload=value)

    assert result is value

    assert (
        hydrated_session.execute(text("SELECT name FROM test_repository")).scalar_one()
        == value.name
    )


def test_repository_select_all(
    hydrated_session: Session, base_repository: SQLAlchemyRepository
):
    stmt = text("INSERT INTO test_repository VALUES(:name)")
    hydrated_session.execute(stmt, {"name": value.name})

    result = base_repository.select_all()

    assert [entity.name for entity in result] == [value.name]

    assert (
        hydrated_session.execute(text("SELECT name FROM test_repository")).scalar_one()
        == value.name
    )


def test_repository_select_by_id(
    hydrated_session: Session, base_repository: SQLAlchemyRepository
):
    stmt = text("INSERT INTO test_repository VALUES(:name)")
    hydrated_session.execute(stmt, {"name": value.name})

    result = base_repository.select_by_id(value.name)

    assert result is not None
    assert result.name == value.name

    assert (
        hydrated_session.execute(text("SELECT name FROM test_repository")).scalar_one()
        == value.name
    )


def test_repository_delete(
    hydrated_session: Session, base_repository: SQLAlchemyRepository
):
    stmt = text("INSERT INTO test_repository VALUES(:name)")
    hydrated_session.execute(stmt, {"name": value.name})

    base_repository.delete(value)

    assert (
        hydrated_session.execute(text("SELECT name FROM test_repository")).scalar()
        is None
    )
