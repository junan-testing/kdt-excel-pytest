#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/15 02:33
# @Author : LYH
# @File : demo.py
# @IDE : PyCharm

# """利用zmail发送邮件"""
# from config.config import *
#
# """"""
# # 1.安装zmail库;pip install zmail
# # 2.导包
# import zmail
#
# username = "lyh2235478004@163.com"
#
# # 邮箱的password是指的授权码，并不是邮箱的登录密码
# password = "WAnpFi5eg43YCriL"
#
# mail = zmail.server(username, password)
# # recipients:收件人，通常都是使用的列表，
# # 收件人需要包含发件人----目前可能已经不存在了，这个机制是邮箱的机制，也可能在某种情况下触发
# # mail：字典的形式  发送邮件的具体邮件内容
# # subject：邮件主题
# # content_text：文本内容（纯文本）
# # content_html：html格式的内容
# # attachments：附件地址，发送邮件的附件
# mail.send_mail(recipients=["liu2235478004@163.com"],
#                mail={
#                    "subject":"接口自动化通知",
#                    "content_html":content_html % report_link
#                })

"""企业微信消息发送"""
import time

import requests
import json

# 1.企业微信没有第三方的库

# 2.企业微信消息同样是webhook地址，可以通过requests库来发送消息
webhook = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=a7531a0a-f8ad-4840-b7c0-27ae94105e9e"
headers = {"Content-Type": "application/json"}

## 文本消息发送
# data = {
#     "msgtype":"text",
#     "text":{
#         "content":"接口自动化通知"
#     }
# }

# # markdown消息发送
# data={
#     "msgtype": "markdown",
#     "markdown": {
#         "content": f"""
# **接口自动化测试概述**
# - **测试时间**：2025-03-03 10:20:00
# - **测试结果**：
#   - 成功：20条
#   - 失败：10条
# - **测试报告链接**：[点击访问]({report_link})
#         """
#     }
# }
#
# resp = requests.post(url=webhook, headers=headers, json=data)
# print(resp.json())

"""__new__方法"""

# __init__：
# 作用：初始化方法，绑定属性和方法
# 调用时机：实例化类的时候调用/创建对象的时候调用

# __new__:
# 作用：返回实例对象，也就是self
# 调用时机：实例化类的时候调用/创建对象的时候调用，
# __new__方法在__init__方法之前执行
# __new__默认每次实例化对象的时候都会调用，在object里面(实际上方法的self，就是__new__返回过来的)

# class A(object):
#
#     def __new__(cls, *args, **kwargs):
#         print("new方法对象")
#         return super().__new__(cls) #super()表示父类对象
#
#     def __init__(self, name):
#         print("初始化方法")
#         self.name = name
#
#     def run(self):
#         print("跑")
#
#
# if __name__ == '__main__':
#     a = A("jack")


# """单例模式"""
#
#
# class A:
#     def __init__(self):
#         print("初始化方法")
#
#
# class B:
#     # 重写new方法
#     _instance = None  # _表示私有属性
#
#     def __new__(cls, *args, **kwargs):
#         if not cls._instance:
#
#             cls._instance = super().__new__(cls)
#         return cls._instance
#
#     def __init__(self):
#         print("B的初始化方法")
#
#
# if __name__ == '__main__':
#     a1 = A()
#     print(a1)
#
#     a3 = A()
#     print(a3)
#
#     print("=" * 100)
#
#     b1 = B()
#     print(b1)
#     b2 = B()
#     print(b2)


# """ 闭包"""
#
#
# def a():
#     number = 11
#
#     def b():
#         c = 10
#         return 100 + number
#
#     return b
#
#
# print(a()())


# """ 装饰器"""
#
#
# # 需求1：在print(1+200)之前打印一个“+++++++++”
# def outer(func):
#     def inner(*args, **kwargs):
#         print("+++++++++")
#         func(*args, **kwargs)
#         print("内函数")
#
#     return inner
#
#
# # 需求1：在print(1+200)之前打印一个“+++++++++”
#
# @outer
# # 原函数
# def add(a, b):
#     print(a + b)
#
#
# if __name__ == '__main__':
#     add(11, 21)

#
# def outer(func):
#     def inner(*args):
#         print("++++++")
#         return func(*args)
#
#     return inner
#
#
# @outer
# def a(x, y):
#     return x + y
#
#
# @outer
# def b(x, y, z):
#     return x + y + z
#
#
# @outer
# class A(object):
#
#     def __init__(self):
#         print("类的初始化")
#
#     def run(self):
#         print("跑")
#
#
# if __name__ == '__main__':
#     a1 = A()
#     print(a1)

# """用装饰器的方式实现单例模式"""
#
#
# def outer(cls):
#     instance = {}
#
#     def inner(*args, **kwargs):
#         if cls not in instance:
#             instance[cls] = cls(*args, **kwargs)
#         return instance[cls]
#
#     return inner
#
#
# @outer
# class A:
#     def __init__(self):
#         print("初始化类")
#
#
# if __name__ == '__main__':
#     a1 = A()
#     a2 = A()
#     print(a1)
#     print(a2)


# """configparser 操作ini文件"""
#
# import configparser
#
# cfg = configparser.ConfigParser()
#
# cfg.read("environment.ini", encoding="utf-8")
#
# print(cfg.sections())
#
# print(cfg.options("mysql"))
#
# print(cfg.get("mysql", "db_host"))
#
# print(cfg.items("mysql"))

# def pytest_addoption(parse):
#     parse.addopton(
#         "env",
#         action="store",
#         default=" test",
#         help="运行环境参数"
#     )

# import os
#
# print(__file__)
# print(os.path.dirname(__file__))
# print(os.path.realpath(__file__))  # 绝对路径
# print(os.path.dirname(os.path.realpath(__file__)))
# print(os.path.dirname(os.path.realpath(__file__)).replace("\\", "/"))
# print(os.path.abspath(__file__))  # 绝对路径

""" 读取csv文件"""

import csv

# with open(" test.csv", "r", encoding="utf8") as fd:
#     data = csv.reader(fd)
#     data=csv.writer()
#     print(data)
#     for row in data:
#         print(row)

# data = [
#     ["name", "age", "city"],
#     ["jack", "21", "cq"],
#     ["tom", "19", "wh"],
#     ["jerry", "20", "cs"]
# ]
#
# with open(" test.csv", "w", encoding="utf8", newline="") as fd:
#     writer = csv.writer(fd)
#     writer.writerows(data)

# data = [
#     {"name": "jack", "age": 21, "city": "wh"},
#     {"name": "tom", "age": 22, "city": "sh"},
#     {"name": "hope", "age": 19, "city": "cq"},
#     {"name": "light", "age": 17, "city": "nn"},
# ]
# fieldnames = ["name", "age", "city"]
# with open(" test.csv", "w", encoding="utf8", newline="") as fq:
#     writer = csv.DictWriter(fq, fieldnames=fieldnames)
#     writer.writeheader()
#     writer.writerows(data)

# import os
#
# # 判断文件是否存在
# if not os.path.exists("test.csv") or os.path.getsize("test.csv") == 0:
#     print("不存在")
# else:
#     print("存在")

# """ 默认字典 """
# from collections import defaultdict
#
# # data = defaultdict(int)
# # data3 = defaultdict(str)
# # data2=dict()
# #
# # print(data["A"])
# data = [
#     {"story": "仓库信息", "order": "1"},
#     {"story": "登录", "order": "1"},
#     {"story": "获取验证码", "order": "1"},
#     {"story": "仓库信息", "order": "3"},
#     {"story": "商品管理", "order": "2"},
#     {"story": "用户管理", "order": "1"},
#     {"story": "仓库信息", "order": "2"},
#     {"story": "商品管理", "order": "1"}
# ]
# order_group = defaultdict(list)
# for i in data:
#     order_group[i["story"]].append(i)
#
# print(order_group)

# """"itemgetter对字典进行排序"""
#
# from operator import itemgetter
# from collections import defaultdict
#
# # #
# # # data = [1, 2, 3, 4, 5, 6]
# # # get_data = itemgetter(1)  # 获取索引为1的元素
# # # print(get_data(data))
# #
# # data2 = {"name": "jack", "age": 20, "sex": "男"}
# # # get_data = itemgetter("name", "age", "sex")
# # # print(get_data(data2))
# #
# # get_data = itemgetter("name", "age")
# # print(get_data(data2))
#
# data = [
#     {"story": "仓库信息", "order": 1},
#     {"story": "登录", "order": 100},
#     {"story": "获取验证码", "order": 99},
#     {"story": "仓库信息", "order": 3},
#     {"story": "商品管理", "order": 200},
#     {"story": "用户管理", "order": 32},
#     {"story": "仓库信息", "order": 123},
#     {"story": "商品管理", "order": 1}
# ]
# order_group = defaultdict(list)
# for i in data:
#     order_group[i["story"]].append(i)
# print(order_group)

"""
all()函数作用：
    判断一个可迭代对象（如列表、元组）中的所有元素是否都为真（或为空）。
    - 全为真 → 返回 True
    - 有一个假 → 返回 False
    - 空序列 → 返回 True
    “全真才真，一假即假，空则为真。”
"""

# list1 = [1, 2]
# list2 = [1, 2]
# print(all(i in list2 for i in list1))

# """setdefault字典设置默认值"""
# dict1 = {"name": "jack"}
# dict1.setdefault("age", 18)
# print(dict1)  # {'name': 'jack', 'age': 18};  #如果字典没有"age"，则设置该键的值为18

"""python多线程"""
# import threading
#
#
# def task(thread_name, delay):
#     print(f"{thread_name}线程开始执行")
#     time.sleep(delay)
#     print(f"{thread_name}线程执行结束")
#
#
# t1 = threading.Thread(target=task, args=("线程1", 2))
# t2 = threading.Thread(target=task, args=("线程2", 2))
# t3 = threading.Thread(target=task, args=("线程3", 1))
# t1.start()
# t2.start()
# t3.start()

# import threading
#
#
# class A(object):
#
#     # 定义一个需要异步执行的函数
#     # 闭包
#     def outer(self,name,delay):
#         def inner_fun():
#             print(f"异步任务开始执行：{name}")
#             time.sleep(delay)
#             print(f"异步任务执行完毕：{name}")
#         # 创建一个子线程，并且启动
#         threading.Thread(target=inner_fun).start()
#
#     # 定义一个主函数，会执行一些逻辑，并启动异步任务
#     def main_fun(self):
#         print("主函数开始运行")
#
#         for i in range(5):
#             print(f"主函数正在处理代码的逻辑：{i}")
#             time.sleep(1)
#
#         # 调用方法来创建一个子线程
#         self.outer("子线程",2)
#
#         for i in range(5):
#             print(f"主函数继续处理代码的逻辑：{i}")
#             time.sleep(1)
#
#         print("主函数结束运行")
#
#
#
# if __name__ == '__main__':
#     A().main_fun()


# """flask开发一个简单的接口"""
#
# from flask import Flask, jsonify, request
#
# app = Flask(__name__)  # 将当前文件当作一个flask应用
#
#
# @app.route("/")
# def hello_flask():
#     return "hello Flask!"
#
#
# @app.route("/get/data")
# def get_data():
#     data = [
#         {
#             "id": 1,
#             "name": "jack",
#             "age": 21,
#             "sex": "男"
#         }, {
#             "id": 2,
#             "name": "jack2",
#             "age": 21,
#             "sex": "男"
#         }, {
#             "id": 3,
#             "name": "jack3",
#             "age": 21,
#             "sex": "男"
#         }, {
#             "id": 4,
#             "name": "jack4",
#             "age": 21,
#             "sex": "男"
#         },
#     ]
#     # jsonify使用和不使用的区别
#     # jsonify可以给返回的头里面自动加上content_type是json格式
#     # jsonify可以防止一些xss攻击
#     # jsonify使用性能会受到一点影响，可以忽略不计
#     return jsonify(data)
#
#
# @app.route("/api/resouce", methods=["POST"])
# def resource():
#     data = {
#         "id": 1,
#         "name": "jack1",
#         "age": 21,
#         "sex": "男"
#     }
#     return jsonify(data)
#
#
# @app.route("/api/resouce2", methods=["POST", "GET", "PUT", "DELETE"])
# def resource2():
#     if request.method == "GET":
#         data = {
#             "id": 2,
#             "name": "jack2",
#             "age": 22,
#             "sex": "男"
#         }
#     else:
#         data = {
#             "id": 3,
#             "name": "lucy",
#             "age": 19,
#             "sex": "女"
#         }
#     return jsonify(data)
#
#
# @app.route("/get/name", methods=["GET"])
# def get_name():
#     id = int(request.args.get("id"))
#     if id != 0:
#         return {
#             "id": id,
#             "name": "jack2",
#             "age": 22,
#             "sex": "男"
#         }
#     else:
#         return {
#             "id": id,
#             "name": "lucy",
#             "sex": "女"
#         }
#
#
# @app.route("/alter/name", methods=["POST"])
# def alter_name():
#     data = request.get_json()
#     id = data.get("id")
#     if id == 100:
#         return {"code": 200, "msg": "修改成功", "id": id}
#     else:
#         return {"code": 200, "msg": "修改成功"}
#
#
# if __name__ == '__main__':
#     app.run(debug=True)

"""获取命令行参数"""
import sys

print(sys.argv)
