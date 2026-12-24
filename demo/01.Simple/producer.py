#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/22 16:43
# @Author : LYH
# @File : work_producer
# @IDE : PyCharm


"""
rabbitmq 简单模式生产者
queue,  队列名称
passive=False,  检查队列是否存在
durable=False,  是否持久化
exclusive=False,  是否独占
auto_delete=False, 是否自动删除队列
arguments=None   其他属性
"""

import pika

# 1.创建证书，输入账号和密码
Credentials = pika.PlainCredentials("admin", "change-me")

# 2.创建RabbitMQ连接对象
# pika.BlockingConnection作用是阻塞当前线程，等待RabbitMQ服务器响应
# pika.ConnectionParameters作用是创建RabbitMQ连接参数对象
conn = pika.BlockingConnection(pika.ConnectionParameters(
    host="your-rabbitmq-host",
    credentials=Credentials
))

# 3.建立RabbitMQ通道
channel = conn.channel()
# 4.声明队列
channel.queue_declare(queue="hello")  # 这个队列名称可以自定义，这里使用hello
# 5.发送消息到队列
message = "hello world2"
channel.basic_publish(
    exchange="",  # 交换机，这里不需要，所以为空
    routing_key="hello",  # 路由，需要和队列名称一致
    body=message  # 需要发送的消息
)

print(f"消息已经发送成功了：{message}")
# 6.关闭连接
conn.close()
