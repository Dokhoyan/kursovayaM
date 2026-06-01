from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from lib.infra.db.session import get_db

DBSession = Annotated[Session, Depends(get_db)]
