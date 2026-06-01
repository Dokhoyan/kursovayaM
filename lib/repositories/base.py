from typing import Generic, TypeVar

from sqlalchemy.orm import Session

from lib.infra.db.base import Base

ModelType = TypeVar("ModelType", bound=Base)


class CRUDBase(Generic[ModelType]):
    def __init__(self, model: type[ModelType]):
        self.model = model

    def get(self, db: Session, obj_id: int) -> ModelType | None:
        return db.get(self.model, obj_id)

    def list(self, db: Session, skip: int = 0, limit: int = 100) -> list[ModelType]:
        return db.query(self.model).offset(skip).limit(limit).all()

    def delete(self, db: Session, obj_id: int) -> ModelType | None:
        db_obj = self.get(db, obj_id)
        if not db_obj:
            return None
        db.delete(db_obj)
        db.commit()
        return db_obj
