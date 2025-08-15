from fastapi import APIRouter
from pydantic import BaseModel,Field,field_validator
from datetime import date
from typing import Union,Optional

app03 = APIRouter()

class Address(BaseModel):
    province: str
    city: str

class User(BaseModel):
    #正则表达式
    #username:str=Field(pattern="^[a-zA-Z0-9]{3,10}$",title="用户名",description="用户名长度在3-10之间，且只能包含字母和数字")
    #name: str|None = None
    name:str
    age: int=Field(default=0,gt=0,lt=100)
    birth:Union[date,None] = None
    friends:list[int]=[]
    description:Optional[str]=None
    #嵌套
    addr:Address|None = None
    
    '''
    field_validator 的第一个参数必须是 cls，因为它是类方法 （classmethod），用于在验证字段时访问模型类的上下文。
    '''
    @field_validator("name")
    def name_must_alpha(cls,value):
        '''
        value.isalpha() 会检查字符串是否只由字母组成，如果是则返回 True，否则返回 False。
        如果返回 False，assert 触发，会抛出 AssertionError，并显示错误信息 "name must be alpha"。
        '''
        assert value.isalpha(), "name must be alpha"
        return value

#嵌套
class Data(BaseModel):
    data:list[User]

@app03.post("/user")
async def user(user:User):
    print(user,type(user))
    return user

@app03.post("/data")
async def data(data:Data):
    print(data,type(data))
    return data