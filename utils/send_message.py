#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/17 19:43
# @Author : LYH
# @File : send_message.py
# @IDE : PyCharm
import json
import logging

import requests
from dingtalkchatbot.chatbot import DingtalkChatbot
from config.config import *
import zmail
import time
from utils.get_test_result_data import get_test_result_data

"""
    发送消息；包含钉钉，企业微信和email邮件
    # 使用面向对象的语法
"""


class SendMessage(object):
    def __init__(self, report_link_new=report_link):  # 初始化的话，调用的时候可以传入新的地址
        self.report_link = report_link_new
        self.now = time.strftime("%Y-%m-%d %H:%M:%S",
                                 time.localtime())  # 输出时间，格式为年-月-日 时:分:秒；time.localtime()表示当前时间；time.strftime()表示格式化时间
        self.result = get_test_result_data()
        self.passed = self.result.get("passed", 0)
        self.failed = self.result.get("failed", 0)  # 默认值给0,避免没有相关数据时显示None

    def send_message(self):
        raise NotImplementedError("发送消息的子类必须实现的方法")


class SendDingDingMessage(SendMessage):
    def send_message(self):
        # 接口测试报告
        # 1.名字：接口自动化测试报告
        # 2.测试时间是什么时间
        # 3.测试结果概述
        # 4.测试报告链接

        ding = DingtalkChatbot(webhook, secret)
        ding.send_markdown("接口自动化测试报告", text=f"""
            **接口自动化测试概述**
- **测试时间** ：{self.now}
- **测试结果** ：
  - 成功：{self.passed}条
  - 失败：{self.failed}条
- **测试报告链接** ： [点击访问]({self.report_link})
        """)


class SendMailMessage(SendMessage):
    def send_message(self):
        # 1.创建一个邮件对象
        mail = zmail.server(mail_username, mail_password)
        # 2.发送邮件
        mail.send_mail(recipients=recipients, mail={
            "subject": "接口自动化通知",
            "content_html": content_html % (self.now, self.passed, self.failed, self.report_link)
        })


class SendChatMessage(SendMessage):
    def send_message(self):
        ## 文本消息发送
        # data = {
        #     "msgtype":"text",
        #     "text":{
        #         "content":"接口自动化通知"
        #     }
        # }

        # markdown消息发送
        data = {
            "msgtype": "markdown",
            "markdown": {
                "content": f"""
        **接口自动化测试概述**
        - **测试时间**：{self.now}
        - **测试结果**：
          - 成功：{self.passed}条
          - 失败：{self.failed}条
        - **测试报告链接**：[点击访问]({self.report_link})
                """
            }
        }
        # requests.post(url=webhook_chat, headers=headers, json=data) #跟下面这个方法等价
        requests.post(url=webhook_chat, headers=headers, data=json.dumps(data))


def send_message():
    """实际使用时，用几个列表就写几个，大部分情况下，应该就只有一种类型"""
    message_object = [
        SendDingDingMessage(),
        SendMailMessage(),
        SendChatMessage()
    ]
    for mo in message_object:
        mo.send_message()


if __name__ == '__main__':
    # 钉钉通知
    # ding = SendDingDingMessage()
    # ding.send_message()

    # 邮件通知
    # mail = SendMailMessage("https://www.sougou.com")  # 传入新地址进去
    # mail.send_message()

    # # 企业微信通知
    # chat = SendChatMessage("https://www.sougou.com")
    # chat.send_message()

    send_message()  # 直接调用这一个方法即可
