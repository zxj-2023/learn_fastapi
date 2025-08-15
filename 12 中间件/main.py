from fastapi import FastAPI, Request
import uvicorn
app = FastAPI()

@app.middleware("http")          # 注册一个全局中间件
async def mid1(request: Request, call_next):
    print("mid1 request")
    response = await call_next(request)   #先让请求继续往后走
    print("mid1 respones")
    return response

@app.middleware("http") 
async def mid2(request: Request, call_next):
    print("mid2 request")
    response = await call_next(request)
    print("mid2 respones")
    return response

@app.get("/")                    # 任意路由
def home():
    print("home")
    return {"msg": "ok"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)