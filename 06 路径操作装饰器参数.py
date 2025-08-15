from fastapi import FastAPI
import uvicorn

app = FastAPI()

'''
tags为接口添加标签，用于在自动生成的文档
summary为接口添加描述
description为接口添加详细描述
response_description为接口返回值描述
deprecated为过时的接口
'''
@app.post("/post", 
        tags=["这是post方法"],
        summary="这是post方法的描述",
        description="这是post方法的详细描述",
        response_description="这是post方法的返回值描述",
        deprecated=True, # 过时的接口
        )
def test():
    return {"method": "post方法"}

if __name__ == "__main__":
    uvicorn.run("06 路径操作装饰器参数:app", port=8080,  reload=True)