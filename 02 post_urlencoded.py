import socket

# 创建 socket 连接
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 8080))

# 构造 POST 请求报文
path = "/"  # 目标路径
headers = {
    "Host": "127.0.0.1",
    "Content-Type": "application/x-www-form-urlencoded",  # 数据格式
    "Content-Length": len("username=admin&password=123456")  # 数据长度
}
body = "username=admin&password=123456"  # 请求体（表单数据）

# 拼接请求报文
request = f"POST {path} HTTP/1.1\r\n"
for k, v in headers.items():
    request += f"{k}: {v}\r\n"
request += "\r\n"  # 空行分隔头部与主体
request += body

# 发送请求
client.send(request.encode('utf-8'))

# 接收响应
response = client.recv(4096)
print(response.decode('utf-8'))
client.close()