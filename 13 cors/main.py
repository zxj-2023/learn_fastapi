from fastapi import FastAPI, Request
import uvicorn
app = FastAPI()


@app.get("/")                    # 任意路由
def home():
    print("home")
    return {"msg": "ok"}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)