from tortoise.models import Model
from tortoise import fields
'''
Model 是所有数据模型的基类，通过继承 Model 可定义数据库表的结构。每个 Model 子类对应一张数据库表，其类属性定义了表的字段（列）及其约束。
fields 提供了多种字段类型，用于定义数据库表的列及其约束。
'''
class Student(Model):
    id = fields.IntField(pk=True)#该字段会被指定为模型的主键
    name = fields.CharField(max_length=50,description="姓名")
    pwd = fields.CharField(max_length=50,description="密码")
    sno = fields.IntField(description="学号")
    #一对多关系
    Class = fields.ForeignKeyField(
        "models.Class",#关联的模型类
        related_name="students",#反向查询时的名称
        on_delete=fields.CASCADE,#级联删除
        description="班级"
    )
    #多对多关系
    Course_id = fields.ManyToManyField(
        "models.Course",#关联的模型类
        related_name="students",#反向查询时的名称
        description="课程"
    )

class Course(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=50,description="课程名称")
    addr = fields.CharField(max_length=50,description="上课地点")
    #一对多关系
    teacher_id = fields.ForeignKeyField(
        "models.Teacher",#关联的模型类
        related_name="courses",#反向查询时的名称
        on_delete=fields.CASCADE,#级联删除
        description="老师"
    )

class Class(Model):
    id = fields.IntField(pk=True)
    name= fields.CharField(max_length=50,description="班级名称")

class Teacher(Model):
    id =fields.IntField(pk=True)
    name = fields.CharField(max_length=50,description="老师姓名")
    pwd = fields.CharField(max_length=50,description="密码")
    sno = fields.IntField(description="工号")