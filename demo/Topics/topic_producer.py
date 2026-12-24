#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/22 16:43
# @Author : LYH
# @File : topic_producer.py
# @IDE : PyCharm


"""
rabbitmq 订阅发布模式生产者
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
# 4.声明一个主题交换器
channel.exchange_declare(exchange="topic_logs", exchange_type="topic")  # exchange_type="topic" 表示指定使用主题交换机
# 5.发布消息到交换器
message = "hello world11"
routing_key = "kern.cctv"  # 设置路由键
channel.basic_publish(
    exchange="topic_logs",  # 交换器名称
    routing_key=routing_key,  # 路由名称，这里为空，表示使用默认路由
    body=message  # 消息内容
)

print(f"消息已经发送成功了：{message}")
# 6.关闭连接
conn.close()
