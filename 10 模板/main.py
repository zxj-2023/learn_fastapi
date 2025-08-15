from fastapi import FastAPI,Request
import uvicorn
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates=Jinja2Templates(directory="templates")

@app.get("/index")
def index(request: Request):
    #数据库
    name="World"
    books=["Python", "Java", "C++"]
    user={"name":"Tom", "age":18}

    return templates.TemplateResponse(
        "index.html",#模板文件
        {
            "request": request,# FastAPI需要一个request对象
            "name": name,
            "books": books,
            "user": user
        }#context上下文对象
    )

if __name__ == "__main__":
    uvicorn.run("main:app", port=8080,  reload=True)