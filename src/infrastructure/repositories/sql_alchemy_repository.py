from collections.abc import Sequence
from typing import Any

from sqlalchemy.orm.session import Session
from sqlalchemy.sql.expression import select

from src.infrastructure.config.sql_alchemy_database import DatabaseModel


class SQLAlchemyRepository[TEntity: DatabaseModel]:
    entity: type[TEntity]
    session: Session

    def __init__(self, session: Session) -> None:
        self.session = session

    def insert(self, payload: TEntity) -> TEntity:
        self.session.add(payload)
        self.session.flush()
        return payload

    def select_all(self) -> Sequence[TEntity]:
        return self.session.scalars(select(self.entity)).all()

    def select_by_id(self, id: Any) -> TEntity | None:
        return self.session.get(self.entity, id)

    def delete(self, entity: TEntity) -> None:
        self.session.delete(entity)
