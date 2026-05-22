from typing import Optional
from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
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
    query = """SELECT * FROM posts"""
    posts = execute_db_query(query)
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
    query = """SELECT * FROM posts ORDER BY created_at desc LIMIT 1"""
    post = execute_db_query(query)
    if len(post) == 0:
        raise HTTPException(status_code=404, detail = f"No Post available")
    return {"data": post}

@app.get("/posts/{id}")
def get_post(id: int):
    query = """SELECT * FROM posts WHERE id = %s"""
    post = execute_db_query(query, (id,))
    if not post:
        raise HTTPException(status_code=404, detail = f"ID {id} not found")
    return {"data": post}

@app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    query = """DELETE FROM posts WHERE id = %s returning *"""
    post = execute_db_query(query, (id,))
    if not post:
        raise HTTPException(status_code=404, detail=f"ID {id} not found")

@app.put("/posts/{id}")
def update_post(id: int, payload: Post):
    query = """UPDATE posts SET title = %s, content = %s WHERE id = %s RETURNING *"""
    updated_post = execute_db_query(query, (payload.title, payload.content, id))
    if not updated_post:
        raise HTTPException(status_code=404, detail=f"ID {id} not found")
    return {"data": updated_post}