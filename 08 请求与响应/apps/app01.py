from fastapi import APIRouter

app01 = APIRouter()

@app01.get("/user/1")
def get_user_1():
    return {"user": "get root user"}

@app01.get("/user/{user_id}")
def get_user(user_id: int):
    print(user_id)
    return {"user": f"get user {user_id}"}

@app01.get("/article/{article_id}")
def get_article(article_id: int):
    print(article_id)
    return {"article": f"get article {article_id}"}