from sqlalchemy.orm import Session

from lib.repositories.base import CRUDBase
from lib.domain.models.product import Product
from lib.domain.schemas.product import ProductCreate, ProductUpdate


class CRUDProduct(CRUDBase[Product]):
    def create(self, db: Session, data: ProductCreate) -> Product:
        db_obj = Product(**data.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(self, db: Session, db_obj: Product, data: ProductUpdate) -> Product:
        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj


product_crud = CRUDProduct(Product)
