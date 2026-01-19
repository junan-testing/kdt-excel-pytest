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
import requests
import json

from config.config import report_link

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


"""configparser 操作ini文件"""

import configparser

cfg = configparser.ConfigParser()

cfg.read("environment.ini", encoding="utf-8")

print(cfg.sections())

print(cfg.options("mysql"))

print(cfg.get("mysql", "db_host"))

print(cfg.items("mysql"))
