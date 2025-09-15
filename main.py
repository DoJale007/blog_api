from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid


app = FastAPI()


# Pydantic Class Model
class BlogModel(BaseModel):
    title: str
    author: str


# In memory database which is a list of dictionaries

blogs = []


@app.get("/")
def read_root():
    return {"Message": "Welcome to the Ultimate Blog API"}


@app.get("/blogs")
def get_all_blogs():
    return {"Blogs": blogs}


@app.get("/blogs/{blog_id}")
def get_blog_by_id(id: str):
    for blog in blogs:
        if blog["id"] == id:
            return blog
    raise HTTPException(status_code=404, detail="Blog Unavailable")


@app.post("/blogs")
def post_blog(blog: BlogModel):
    new_blog = {
        "id": str(uuid.uuid4()),
        "title": blog.title,
        "author": blog.author,
    }
    blogs.append(new_blog)
    return {"Message": "Blog Uploaded Successfully."}


@app.put("/blogs/{blog_id}")
def update_blog(blog_id: str, updated_blog: BlogModel):
    for blog in blogs:
        if blog["id"] == blog_id:
            blog.update(
                {
                    "title": updated_blog.title,
                    "author": updated_blog.author,
                }
            )
            return {"Message": "Blog Updated successfully"}


@app.delete("/blogs/{blog_id}")
def delete_blog_by_id(id: str):
    for blog in blogs:
        if blog["id"] == id:
            blogs.remove(blog)
            return {"Message": "Blog Deleted."}
    raise HTTPException(status_code=404, detail="Blog not detected to be deleted")
