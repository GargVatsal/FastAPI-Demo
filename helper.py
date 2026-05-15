from contextlib import contextmanager
import psycopg

posts = [
    {
        "title": "post 1",
        "content": "this is post 1",
        "id": 1
    },
    {
        "title": "post 2",
        "content": "this is post 2",
        "id": 2
    }
]

def get_all_posts():
    return posts

def get_post_by_id(id: int):
    return next((post for post in posts if post.get("id") == id), None)