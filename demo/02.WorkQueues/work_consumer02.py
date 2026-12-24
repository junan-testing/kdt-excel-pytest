#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/22 20:06
# @Author : LYH
# @File : work_consumer02.py
# @IDE : PyCharm

"""
rabbitmq 工作队列消费者;一生产者对多消费者
"""

import pika


# 消息处理回调函数
def call_back(ch, method, properties, body):  # 固定写法，函数参数为消息
    print(body.decode("utf-8"), flush=True)  # 打印消息,flush=True表示打印消息后自动换行
    ch.basic_ack(delivery_tag=method.delivery_tag)  # 手动确认消息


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
channel.queue_declare(queue="work", durable=True)  # durable=True表示队列持久化
channel.basic_qos(prefetch_count=1)  # prefetch_count设置每次从队列中拉取的消息数量

# 5.设置回调函数来消费消息
channel.basic_consume(
    queue="work",  # 队列名称,要和需要拉取消息的队列名称保持一致
    on_message_callback=call_back,  # 回调函数，函数参数为消息
    # 这次不自动确认了，需要手动确认，手动确认在回调函数中进行确认
)

# 6.开始消费消息
channel.start_consuming()

print("消息已经消费完毕")