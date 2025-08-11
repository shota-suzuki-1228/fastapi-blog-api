from fastapi import FastAPI
import models
from database import engine
from routers import users,tags,auth,articles



models.Base.metadata.create_all(bind=engine)

app = FastAPI()


app.include_router(users.router)
app.include_router(auth.router)
app.include_router(tags.router)
app.include_router(articles.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}