from pydantic import BaseModel
from datetime import datetime
from typing import List,Optional


class TagBase(BaseModel):
    name: str

class TagCreate(TagBase):
    pass

class Tag(TagBase):
    id: int

    class Config:
        orm_mode = True


class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    password: str 

class User(UserBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True


class ArticleBase(BaseModel):
    title: str
    content: str

class ArticleUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    tag_ids: Optional[List[int]] = None

class ArticleCreate(ArticleBase):

    tag_ids: List[int] = [] 

class Article(ArticleBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: datetime
    owner: User 
    tags: List[Tag] = []

    class Config:
        orm_mode = True

class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    pass

class Comment(CommentBase):
    id: int
    owner_id: int
    article_id: int
    created_at: datetime
    owner: User

    class Config:
        orm_mode = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None