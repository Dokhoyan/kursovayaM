from sqlalchemy.orm import Session

from lib.repositories.base import CRUDBase
from lib.domain.models.category import Category
from lib.domain.schemas.category import CategoryCreate, CategoryUpdate


class CRUDCategory(CRUDBase[Category]):
    def create(self, db: Session, data: CategoryCreate) -> Category:
        db_obj = Category(**data.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, db_obj: Category, data: CategoryUpdate) -> Category:
        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj


category_crud = CRUDCategory(Category)
