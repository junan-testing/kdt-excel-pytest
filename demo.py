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

# markdown消息发送
data={
    "msgtype": "markdown",
    "markdown": {
        "content": f"""
**接口自动化测试概述**
- **测试时间**：2025-03-03 10:20:00
- **测试结果**：
  - 成功：20条
  - 失败：10条
- **测试报告链接**：[点击访问]({report_link})
        """
    }
}

resp = requests.post(url=webhook, headers=headers, json=data)
print(resp.json())
