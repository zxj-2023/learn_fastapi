from fastapi import APIRouter

from fastapi import Request

app06 = APIRouter()

@app06.post("/items")
async def items(request: Request):
    print("url:", request.url)
    print("客户端ip:", request.client.host)
    print("请求头:", request.headers)
    print("客户端宿主",request.headers.get("user-agent"))
    print("cookie:", request.cookies)
    return {
        "url": request.url,
        "client_ip": request.client.host,
        "headers": request.headers,
        "user_agent": request.headers.get("user-agent"),
        "cookies": request.cookies
    }