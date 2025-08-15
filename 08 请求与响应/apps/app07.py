from fastapi import APIRouter
from pydantic import BaseModel,EmailStr

app07 = APIRouter()

class UserIn(BaseModel):
    username: str
    password: str
    email: EmailStr
    full_name: str|None = None

class UserOut(BaseModel):
    username: str
    email: EmailStr
    full_name: str|None = None

class Item(BaseModel):
    name:str
    description: str|None = None
    price: float
    tax:float=10.5
    tags: list[str]|None = None

#模拟数据库
items={
    "item01":Item(name="item01",price=10.5),
    "item02":Item(name="item02",description="item02",price=20.5,tax=20.5,tags=["tag1","tag2"]),
    "item03":Item(name="item03",description="item03",price=30.5,tax=30.5,tags=["tag1","tag2"]),
}

@app07.post("/user02",response_model=UserOut)
async def create_user(user: UserIn):
    # 这里可以进行一些处理，比如将用户信息存储到数据库中
    return user

@app07.get("/items/{item_id}",response_model=Item,response_model_exclude_unset=True)
async def read_item(item_id: str):
    return items[item_id]