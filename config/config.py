#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 23:44
# @Author : LYH
# @File : config.py
# @IDE : PyCharm

"""公共配置信息"""

# # 环境基准地址
BASE_URL = "http://192.168.10.164:5173"

# 测试用例文件配置

FILE_PATH = "./data/测试用例完整版.xlsx"  # 设置相对路径
SHEET_NAME = "Sheet1"

# mysql资源销毁;清理测试数据
SQL1 = "delete from base_data_store_center where code like 'test_ck_%';"
SQL2 = """delete from op_logs where extra like '{"code":"test_ck_%';"""
SQL3 = ""

# # 钉钉消息通知的配置
# webhook = "https://oapi.dingtalk.com/robot/send?access_token=6fde2be55677d3a7f0fa43a6e374c8606eb91093666d071cac481aefbefb1d9e"
# secret = "SECc3f95f5a50f306757ea308e987fbdf09bbd4bff2b856dd9c047704327e8e293f"
#
# # 查看测试报告地址
# report_link = "https://www.baidu.com"
#
# # 企业微信消息通知的配置
# webhook_chat = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=a7531a0a-f8ad-4840-b7c0-27ae94105e9e"
# headers = {"Content-Type": "application/json"}
#
# # 邮件消息通知的配置
# mail_username = "lyh2235478004@163.com"
# mail_password = "WAnpFi5eg43YCriL"  # 邮箱授权码
# recipients = ["liu2235478004@163.com", "liu2235478004@163.com"]  # 收件人列表

# json测试结果存放的目录
report_path = "./report/json_report"

# 环境配置文件路径
env_ini_path = "./config/environment.ini"

# 消息通知相关的路径
message_ini_path = "./config/message.ini"
