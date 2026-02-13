from typing import Optional
from fastapi import Body, FastAPI
from pydantic import BaseModel

app = FastAPI()

class Post(BaseModel):
    title: str
    content: str  
    published: bool = True
    rating: Optional[int] = None

@app.get("/")
def read_root():
    return {"message": "Welcome to my API!!!!"}

@app.get("/posts")
def get_post():
    return {"data": "This is your post"}

@app.post("/createposts")
def create_post(post: Post):
    print(post)
    print(post.dict())
    return {"data": post}