#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 23:44
# @Author : LYH
# @File : config.py
# @IDE : PyCharm

"""公共配置信息"""

# 测试环境URL配置
BASE_URL = "http://192.168.10.164:5173"

# 测试用例文件配置

FILE_PATH = "./data/测试用例完整版.xlsx"  # 设置相对路径
SHEET_NAME = "Sheet1"

# mysql配置
DB_HOST = "192.168.10.164"
DB_PORT = 3306
DB_NAME = "xingyun"
DB_USER = "root"
DB_PASSWORD = "123456"

# mysql资源销毁;清理测试数据
SQL1 = "delete from base_data_store_center where code like 'test_ck_%';"
SQL2 = """delete from op_logs where extra like '{"code":"test_ck_%';"""
SQL3 = ""

# 钉钉消息通知的配置
webhook = "https://oapi.dingtalk.com/robot/send?access_token=6fde2be55677d3a7f0fa43a6e374c8606eb91093666d071cac481aefbefb1d9e"
secret = "SECc3f95f5a50f306757ea308e987fbdf09bbd4bff2b856dd9c047704327e8e293f"

# 查看测试报告地址
report_link = "https://www.baidu.com"

# 企业微信消息通知的配置
webhook_chat = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=a7531a0a-f8ad-4840-b7c0-27ae94105e9e"
headers = {"Content-Type": "application/json"}

# 邮件消息通知的配置
mail_username = "lyh2235478004@163.com"
mail_password = "WAnpFi5eg43YCriL"  # 邮箱授权码
recipients = ["liu2235478004@163.com", "liu2235478004@163.com"]  # 收件人列表
content_html = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>接口自动化测试报告</title>
    <style>
        body {
            font-family: 'Segoe UI', system-ui, sans-serif;
            line-height: 1.6;
            max-width: 800px;
            margin: 2rem auto;
            padding: 0 20px;
            background-color: #f5f5f5;
        }

        .report-card {
            background: white;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            padding: 2rem;
        }

        h1 {
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 0.5em;
            margin-bottom: 1.5rem;
            font-size: 2.2rem;
        }

        .metadata {
            margin-bottom: 1.5rem;
            color: #7f8c8d;
            font-size: 0.95rem;
        }

        .result-stats {
            display: flex;
            gap: 2rem;
            margin: 1.5rem 0;
        }

        .stat-item {
            flex: 1;
            text-align: center;
            padding: 1rem;
            border-radius: 8px;
        }

        .success {
            background: #e8f5e9;
            color: #2e7d32;
        }

        .failure {
            background: #ffebee;
            color: #c62828;
        }

        a.report-link {
            display: inline-block;
            padding: 0.8rem 1.5rem;
            background: #3498db;
            color: white !important;
            text-decoration: none;
            border-radius: 6px;
            transition: background 0.3s ease;
        }

        a.report-link:hover {
            background: #2980b9;
        }
    </style>
</head>
<body>
    <article class="report-card">
        <header>
            <h1>接口自动化测试概述</h1>
            <div class="metadata">
                <strong>测试时间：</strong>%s
            </div>
        </header>

        <section>
            <h2>测试结果</h2>
            <div class="result-stats">
                <div class="stat-item success">
                    <div style="font-size: 1.8rem; font-weight: bold;">%d</div>
                    <div>成功</div>
                </div>
                <div class="stat-item failure">
                    <div style="font-size: 1.8rem; font-weight: bold;">%d</div>
                    <div>失败</div>
                </div>
            </div>
        </section>

        <section style="margin-top: 2rem;">
            <a href="%s" class="report-link">点击访问完整测试报告</a>
        </section>
    </article>
</body>
</html>
"""

# json测试结果存放的目录
report_path = "./report/json_report"
