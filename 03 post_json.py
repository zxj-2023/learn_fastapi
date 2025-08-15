import requests
import json

# 定义请求地址
url = "http://127.0.0.1:8080"
# 定义 JSON 数据（字典格式）
data = {
    "username": "admin",
    "password": "123456"
}

# 发送 POST 请求
response = requests.post(
    url, 
    json=data  # 使用 json 参数自动序列化字典并设置 Content-Type: application/json
)

# 输出响应结果
print("状态码:", response.status_code)
print("响应内容:", response.text)  # 使用 text 获取原始响应文本