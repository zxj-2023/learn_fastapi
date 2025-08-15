from fastapi import APIRouter

app02 = APIRouter()

@app02.get("/jobs/{kind1}")
async def get_jobs(kind1: str, kind2:str|None=None, kind3: str="None"):#增加默认值，可选填
    #基于查询参数的值来执行不同的操作
    return {
        "kind1": kind1,
        "kind2": kind2,
        "kind3": kind3
    }