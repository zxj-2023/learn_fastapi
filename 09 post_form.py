import requests

# 目标 URL
url = "http://127.0.0.1:8080/app04/register"

# 表单数据（键值对）
data = {
    "username": "test_user",
    "password": "secure_password_123"
}
'''
通过 requests.post() 的 data 参数传递表单数据，该参数接受字典或字符串格式的数据。requests 会自动将其编码为 application/x-www-form-urlencoded 格式
'''
# 发送 POST 请求
response = requests.post(
    url, 
    data=data
    )

# 输出响应结果
print("状态码:", response.status_code)
print("响应内容:", response.text)