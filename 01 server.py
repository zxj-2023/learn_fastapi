#web应用程序：遵循http协议
import socket
sock=socket.socket()
sock.bind(("127.0.0.1",8080))
sock.listen(5)
while True:
    '''
    conn 表示新建立的套接字对象，用于在服务器和客户端之间进行数据传输。
    addr 是一个元组，它包含了连接进来的客户端的 IP 地址和端口号。
    '''
    conn, addr = sock.accept()#阻塞等待客户端连接
    data=conn.recv(4096)#请求报文
    # data 是一个字节串，包含了客户端发送的请求信息。
    print("客户端发送的请求信息：\n",data)
    conn.send(b"HTTP/1.1 200 ok\r\nserver:zxj\r\n\r\nhello world")#响应首行+响应头+响应体
    conn.close()