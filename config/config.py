#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 23:44
# @Author : LYH
# @File : config.py
# @IDE : PyCharm

"""公共配置信息"""
import os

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
