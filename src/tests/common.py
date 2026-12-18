from sqlalchemy.orm import mapped_column
from sqlalchemy.orm.base import Mapped
from sqlalchemy.sql.sqltypes import String

from src.infrastructure.config.sql_alchemy_database import DatabaseModel
from src.infrastructure.repositories.sql_alchemy_repository import SQLAlchemyRepository


class RepositoryEntity(DatabaseModel):
    __tablename__ = "test_repository"
    name: Mapped[str] = mapped_column(String, primary_key=True, unique=True)


class Repository(SQLAlchemyRepository[RepositoryEntity]):
    entity = RepositoryEntity
