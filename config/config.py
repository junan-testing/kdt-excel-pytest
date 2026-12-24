#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 23:44
# @Author : LYH
# @File : config.py
# @IDE : PyCharm

"""公共配置信息"""
from config.path_manage import get_excel_file, get_msg_path, get_env_path, get_report_path, get_slow_api_path

# # 环境基准地址;已经改为配置ini文件设置
# BASE_URL = "http://127.0.0.1:5173"

# 测试用例文件配
FILE_PATH = get_excel_file()  # 设置相对路径
SHEET_NAME = "Sheet1"

# mysql资源销毁;清理测试数据
SQL1 = "delete from base_data_store_center where code like 'test_ck_%';"
SQL2 = """delete from op_logs where extra like '{"code":"test_ck_%';"""
SQL3 = ""

# # 钉钉消息通知的配置
# webhook = "https://oapi.dingtalk.com/robot/send?access_token=YOUR_DINGTALK_ACCESS_TOKEN"
# secret = "YOUR_DINGTALK_SECRET"
#
# # 查看测试报告地址
# report_link = "https://www.baidu.com"
#
# # 企业微信消息通知的配置
# webhook_chat = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=YOUR_WECHAT_WEBHOOK_KEY"
# headers = {"Content-Type": "application/json"}
#
# # 邮件消息通知的配置
# mail_username = "your-email@example.com"
# mail_password = "YOUR_SMTP_AUTH_CODE"  # 邮箱授权码
# recipients = ["recipient@example.com", "recipient@example.com"]  # 收件人列表

# json测试结果存放的目录
report_path = get_report_path()

# 环境配置文件路径
env_ini_path = get_env_path()

# 消息通知相关的路径
message_ini_path = get_msg_path()

# 慢接口存放路径
slow_api_path = get_slow_api_path()
