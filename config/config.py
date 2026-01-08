#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 23:44
# @Author : LYH
# @File : config.py
# @IDE : PyCharm

"""公共配置信息"""
import os

# 测试环境URL配置
BASE_URL = "http://192.168.11.131:8888/api/private/v1"

# 测试用例文件配置
BASE_FILE_PATH = os.path.dirname(os.path.dirname(__file__))  # 获取项目根目录地址
FILE_PATH = os.path.join(BASE_FILE_PATH + "\data\测试用例.xlsx")  # 设置绝对路径
SHEET_NAME = "Sheet1"

# mysql配置
DB_HOST = "192.168.11.131"
DB_PORT = 3306
DB_NAME = "mydb"
DB_USER = "root"
DB_PASSWORD = "123456"

# mysql资源销毁;清理测试数据
SQL1 = "DELETE FROM sp_manager WHERE mg_name = 'JAY';"
SQL2 = ""
SQL3 = ""
