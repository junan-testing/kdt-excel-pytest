#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/14 17:19
# @Author : LYH
# @File : conftest.py
# @IDE : PyCharm
import pymysql
import pytest
from config.config import *
from utils.database import Database

"""
    根据实际需要编写具体的胶水文件函数
"""


@pytest.fixture(scope="session", autouse=True)
def destroy_data():
    print("初始化数据")
    yield
    Database().execute_sql(SQL1, SQL2) #销毁全部测试数据
    # sqls = [
    #     SQL1,SQL2
    # ]
    # print("\n" + "-" * 60)
    # print("\n销毁全部数据")
    # conn = pymysql.Connect(
    #     host=DB_HOST,
    #     port=DB_PORT,
    #     database=DB_NAME,
    #     user=DB_USER,
    #     password=DB_PASSWORD,
    #     charset="utf8",
    #     autocommit=True  # 自动提交
    # )
    # cur = conn.cursor()
    # # 执行语句
    # for sql in sqls:
    #     cur.execute(sql)
    # print(f"受影响行数：[{conn.affected_rows()}]行")
    # # 关闭游标和连接
    # cur.close()
    # conn.close()
