from typing import Optional
from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
from random import randrange
from helper import *

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    rating: Optional[int] = None

app = FastAPI()


@app.get('/')
def root():
    return {'name': 'Vatsal Garg'}

@app.get('/posts')
def get_posts():
    posts = get_all_posts()
    if len(posts) == 0:
        raise HTTPException(status_code=404, detail = f"No Post available")
    return {"data": posts}

@app.post('/posts', status_code=status.HTTP_201_CREATED)
def create_posts(payload: Post):
    posts = execute_db_query("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING *""",
                     (payload.title, payload.content, payload.published))
    return {"data": posts}

@app.get("/posts/latest")
def get_latest_post():
    if len(posts) == 0:
        raise HTTPException(status_code=404, detail = f"No Post available")
    return {"data": posts[-1]}

@app.get("/posts/{id}")
def get_post(id: int):
    post = get_post_by_id(id)
    if post is None:
        raise HTTPException(status_code=404, detail = f"ID {id} not found")
    return {"data": post}

@app.delete("/posts/{id}")
def delete_post(id: int):
    post = get_post_by_id(id)
    if post is None:
        raise HTTPException(status_code=404, detail=f"ID {id} not found")
    posts.remove(post)
    if get_post_by_id(id) is None:
        return {"data":"Post deleted"}

@app.put("/posts/{id}")
def update_post(id: int, payload: Post):
    updated_post = payload.model_dump()
    for i, p in enumerate(posts):
        if p.get("id") == id:
            updated_post["id"] = id
            posts[i] = updated_post
            return {"data": updated_post}
    raise HTTPException(status_code=404, detail=f"ID {id} not found")