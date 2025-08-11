from sqlalchemy.orm import Session
import schemas, security, models


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = security.get_password_hash(user.password)
    db_user = models.User(
        email=user.email,
        username=user.username,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_tag_by_name(db: Session, name: str):
    return db.query(models.Tag).filter(models.Tag.name == name).first()

def create_tag(db: Session, tag: schemas.TagCreate):
    db_tag = models.Tag(name=tag.name)
    db.add(db_tag)
    db.commit()
    db.refresh(db_tag)
    return db_tag

def get_tags(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Tag).offset(skip).limit(limit).all()

def create_article(db: Session, article: schemas.ArticleCreate, owner_id: int):
    tags = db.query(models.Tag).filter(models.Tag.id.in_(article.tag_ids)).all()


    db_article = models.Article(
        title=article.title,
        content=article.content,
        owner_id=owner_id,
        tags=tags
    )
    
    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    return db_article

def get_articles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Article).offset(skip).limit(limit).all()

def get_article(db: Session, article_id: int):
    return db.query(models.Article).filter(models.Article.id == article_id).first()

def update_article(db: Session, article_id: int, article: schemas.ArticleUpdate):
    db_article = db.query(models.Article).filter(models.Article.id == article_id).first()
    if not db_article:
        return None

    # 更新データがあるフィールドだけを更新する
    update_data = article.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        if key == "tag_ids":
            # タグが更新された場合、新しいタグリストを設定
            tags = db.query(models.Tag).filter(models.Tag.id.in_(value)).all()
            setattr(db_article, "tags", tags)
        else:
            setattr(db_article, key, value)

    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    return db_article

def delete_article(db: Session, article_id: int):
    db_article = db.query(models.Article).filter(models.Article.id == article_id).first()
    if not db_article:
        return None
    
    db.delete(db_article)
    db.commit()
    return db_article