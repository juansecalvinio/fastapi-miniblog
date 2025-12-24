from fastapi import FastAPI, HTTPException, Query, Body

app = FastAPI(title="Mini Blog API", version="1.0.0")

BLOG_POSTS = [
    {"id": 1, "title": "Hello from FastAPI",
        "content": "This is the content of the first post."},
    {"id": 2, "title": "Introducing Django",
        "content": "This is the content of the second post."},
    {"id": 3, "title": "Golang for Beginners",
        "content": "This is the content of the third post."},
    {"id": 4, "title": "Mastering Typescript",
        "content": "This is the content of the fourth post."},
]


@app.get("/")
def home():
    return {"message": "Welcome to the Mini Blog API!"}


@app.get("/posts")
def list_posts(query: str | None = Query(default=None, description="Text to search by title")):
    if query:
        # Using list comprehension for filtering
        # ----------------------------------
        results = [post for post in BLOG_POSTS if query.lower()
                   in post["title"].lower()]
        return {"data": results, "query": query}

        # Traditional loop for filtering
        # ----------------------------------
        # results = []
        # for post in BLOG_POSTS:
        #     if query.lower() in post["title"].lower():
        #         results.append(post)
        # return {"data": results, "query": query}

    return {"data": BLOG_POSTS, "query": None}


@app.get("/posts/{post_id}")
def get_posts(post_id: int, content: bool | None = Query(default=True, description="Query param to show content")):
    for post in BLOG_POSTS:
        if post["id"] == post_id:
            if not content:
                result = post.copy()
                result.pop("content")
                return {"data": result, "query": content}
            return {"data": post, "query": content}
    return {"error": "Post not found"}


@app.post("/posts")
def create_post(post: dict = Body(...)):  # ... "elipses" means required
    if "title" not in post or "content" not in post:
        return {"error": "Title and content are required."}

    if not str(post["title"]).strip():
        return {"error": "Title cannot be empty."}
    if not str(post["content"]).strip():
        return {"error": "Content cannot be empty."}

    new_id = (BLOG_POSTS[-1]["id"] + 1) if BLOG_POSTS else 1
    new_post = {"id": new_id,
                "title": post["title"], "content": post["content"]}
    BLOG_POSTS.append(new_post)
    return {"message": "Post created successfully.", "data": new_post}


@app.put("/posts/{post_id}")
def update_post(post_id: int, data: dict = Body(...)):
    for post in BLOG_POSTS:
        if post["id"] == post_id:
            if "title" in data:
                post["title"] = data["title"]
            if "content" in data:
                post["content"] = data["content"]
            return {"message": "Post updated successfully.", "data": post}

    raise HTTPException(status_code=404, detail="Post not found")


@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post_id: int):
    for index, post in enumerate(BLOG_POSTS):
        if post["id"] == post_id:
            BLOG_POSTS.pop(index)
            return  # No content to return, only status_code 204

    raise HTTPException(status_code=404, detail="Post not found")
