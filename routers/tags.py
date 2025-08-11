from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Annotated

import crud
import schemas
import database
import security
import models

router = APIRouter(
    prefix="/tags",
    tags=["Tags"],
)

@router.post("/", response_model=schemas.Tag)
def create_tag_endpoint(
    tag: schemas.TagCreate,
    current_user: Annotated[models.User, Depends(security.get_current_user)],
    db: Session = Depends(database.get_db),
):

    db_tag = crud.get_tag_by_name(db, name=tag.name)
    if db_tag:
        raise HTTPException(status_code=400, detail="Tag already registered")
    return crud.create_tag(db=db, tag=tag)

@router.get("/", response_model=List[schemas.Tag])
def read_tags_endpoint(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    tags = crud.get_tags(db, skip=skip, limit=limit)
    return tags