from fastapi import APIRouter
from pydantic import BaseModel,Field,field_validator
from datetime import date
from typing import Union,Optional

from fastapi import File,UploadFile
import os
app05 = APIRouter()

@app05.post("/file")
async def file(file: bytes = File(...)):
    #适合小文件上传
    return {
        "filename": "file",
        "size": len(file)
    }

@app05.post("/files")
async def files(files: list[bytes] = File(...)):
    #多文件上传
    for file in files:
        print(len(file))
    return {
        "filename": "files",
        "size": len(files)
    }

@app05.post("/uploadfile")
async def upload_file(file: UploadFile= File(...)):
    #适合大文件上传
    # 获取当前文件的绝对路径
    base_dir = os.path.dirname(os.path.abspath(__file__))
    print(base_dir)
    img_dir = os.path.join(base_dir, "../imgs")
    print(img_dir)
    # 创建目录
    path = os.path.join(img_dir, file.filename)
    #path=os.path.join("../imgs",file.filename)
    print(path)
    with open(path, "wb") as f:
        print("文件名:", file.filename)
        for chunk in file.file:
            f.write(chunk)
    
    return {
        "filename": file.filename
    }