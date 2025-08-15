from fastapi import APIRouter

from db.models import *

#导入模板
from fastapi.templating import Jinja2Templates
from fastapi import Request

student_api=APIRouter()

@student_api.get("")
async def get_students():
    """
    #查询所有学生信息
    students= await Student.all()#获取所有学生信息
    for student in students:
        print(student.id,student.name)
    
    #过滤查询filter
    students= await Student.filter(name__contains="张").all()
    for student in students:
        print(student.id,student.name)
    
    #get学生信息
    stu = await Student.get(id=1)
    print(stu.id,stu.name)
    
    #模糊查询
    #最大值
    stu =await Student.filter(sno__gt=1000).all()
    #最小值
    #stu = await Student.filter(sno__lt=1000).all()
    #范围查询
    #stu = await Student.filter(sno__range=(1000,2000)).all()
    
    #values查询
    stu = await Student.all().values("sno","name")
    """
    
    return{
        "操作":"获取所有学生信息"
    }


@student_api.get("/index.html")
async def get_student_index(request: Request):
    templates=Jinja2Templates(directory="templates")
    Students = await Student.all()
    
    return templates.TemplateResponse("index.html",{
        "request":request,
        "students":Students
    })

@student_api.post("")
async def create_student():
    return{
        "操作":"创建学生信息"
    }

@student_api.get("/{student_id}")
async def get_student(student_id:int):
    return{
        "操作":f"获取学生信息，ID：{student_id}"
    }

@student_api.put("/{student_id}")
async def update_student(student_id:int):
    return{
        "操作":f"更新学生信息，ID：{student_id}"
    }