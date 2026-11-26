from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db import get_session

router = APIRouter()


@router.get("/api/health")
def health(session: Annotated[Session, Depends(get_session)]) -> dict[str, object]:
    count = session.execute(text("SELECT count(*) FROM photos")).scalar_one()
    return {"status": "ok", "photos": count}
