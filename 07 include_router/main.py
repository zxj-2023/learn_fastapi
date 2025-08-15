from fastapi import FastAPI
import uvicorn

from apps.app01.shop import shop
from apps.app02.user import user

app= FastAPI()

app.include_router(shop,
                 prefix="/shop", # 路由前缀
                 tags=["购物中心接口"], # 标签
                 responses={200: {"description": "成功"}} # 响应描述
                 )
app.include_router(user,
                 prefix="/user", # 路由前缀
                 tags=["用户接口"], # 标签
                 responses={200: {"description": "成功"}} # 响应描述
                 )

if __name__ == "__main__":
    uvicorn.run("main:app", port=8080,  reload=True)