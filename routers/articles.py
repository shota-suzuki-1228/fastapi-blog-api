from fastapi import APIRouter, Depends, HTTPException,Response, status
from sqlalchemy.orm import Session
from typing import List, Annotated
import crud,schemas,database,security,models

router = APIRouter(
    prefix="/articles",
    tags=["Articles"],
)

@router.post("/", response_model=schemas.Article)
def create_article_endpoint(
    article: schemas.ArticleCreate, 
    current_user: Annotated[models.User, Depends(security.get_current_user)],
    db: Session = Depends(database.get_db)
):


    return crud.create_article(db=db, article=article, owner_id=current_user.id)

@router.get("/", response_model=List[schemas.Article])
def read_articles_endpoint(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):

    articles = crud.get_articles(db, skip=skip, limit=limit)
    return articles

@router.get("/{article_id}", response_model=schemas.Article)
def read_article_endpoint(article_id: int, db: Session = Depends(database.get_db)):

    db_article = crud.get_article(db, article_id=article_id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article not found")
    return db_article

@router.patch("/{article_id}", response_model=schemas.Article)
def update_article_endpoint(
    article_id: int,
    article_update: schemas.ArticleUpdate,
    current_user: Annotated[models.User, Depends(security.get_current_user)],
    db: Session = Depends(database.get_db)
):

    db_article = crud.get_article(db, article_id=article_id)
    
    if not db_article:
        raise HTTPException(status_code=404, detail="Article not found")
        
    if db_article.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
        
    updated_article = crud.update_article(db=db, article_id=article_id, article=article_update)
    return updated_article

@router.delete("/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_article_endpoint(
    article_id: int,
    current_user: Annotated[models.User, Depends(security.get_current_user)],
    db: Session = Depends(database.get_db)
):

    db_article = crud.get_article(db, article_id=article_id)

    if not db_article:
        raise HTTPException(status_code=404, detail="Article not found")
        
    if db_article.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
        
    crud.delete_article(db=db, article_id=article_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)