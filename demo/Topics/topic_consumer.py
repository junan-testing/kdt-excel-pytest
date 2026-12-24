#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/22 16:44
# @Author : LYH
# @File : topic_consumer.py
# @IDE : PyCharm

"""
rabbitmq 路由模式消费者
"""
import pika


# 消息处理回调函数
def call_back(ch, method, properties, body):  # 固定写法，函数参数为消息
    print(body.decode("utf-8"), flush=True)  # 打印消息,flush=True表示打印消息后自动换行
    # ch.basic_ack(delivery_tag=method.delivery_tag)  # 手动确认消息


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

# 5.声明一个临时队列，绑定到交换器
result = channel.queue_declare(queue="", exclusive=True)  # exclusive=True表示临时队列，队列会在消费者断开连接后自动删除
queue_name = result.method.queue  # 获取队列名称

# 6.把队列绑定到交换器上
binding_keys = ["kern.*", "*.cctv"]  # 使用通配符匹配
for key in binding_keys:
    channel.queue_bind(exchange="topic_logs", queue=queue_name, routing_key=key)  # 使用通配符来匹配路由键

# 7.设置回调函数来消费消息
channel.basic_consume(
    queue=queue_name,  # 队列名称,要和临时队列获取的名称保持一致
    on_message_callback=call_back,  # 回调函数，函数参数为消息
    auto_ack=True  # 这次自动确认即可
)

# 8.开始消费消息
channel.start_consuming()

print("消息已经消费完毕")
