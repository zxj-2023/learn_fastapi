TORTOISE_ORM = {
    "connections": {
        "default": {
            "engine":'tortoise.backends.mysql',#选择数据库引擎，mysql
            "credentials": {
                "host": "localhost",#数据库地址
                "port": 3306,#数据库端口
                "user": "root",#数据库用户名
                "password": "root",#数据库密码
                "database": "fastapi_db",#数据库名称
                'charset': "utf8mb4",#数据库编码
                'echo': True,#是否打印sql语句
                'minsize': 1,#连接池最小连接数
                'maxsize': 5#连接池最大连接数
            }
        }
    },
    "apps": {
        "models": {
            #db.models是我们自己定义的模型类,models在db文件夹下
            "models": ["db.models","aerich.models"],
            "default_connection": "default"
        }
    },
    'use_tz': False,#是否使用时区
    'timezone': 'Asia/Shanghai',#时区
    "generate_schemas": True,
    "add_exception_handlers": True
}
