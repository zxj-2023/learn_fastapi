from fastapi import FastAPI#fastapi类
import uvicorn#uvicorn是一个ASGI服务器，支持异步请求处理

app= FastAPI()#创建一个fastapi实例

@app.get("/")
async def home():
    
    return {"user_id":1001}

@app.get("/shop")
async def shop():
    return {"shop_id":1002}

if __name__ == "__main__":
    uvicorn.run(app="04 fastapi_begin:app",port=8080,reload=True)