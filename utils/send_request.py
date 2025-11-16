#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 20:22
# @Author : LYH
# @File : send_request.py
# @IDE : PyCharm

"""
    封装请求发送
        因为@allure.step()只能作用于函数，所以需要对http进行封装，另外也需要对数据库请求进行封装
"""
import logging

import allure
import pymysql
import requests

from config.config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD


@allure.step("2.发送HTTP请求")
def send_http_request(request_data):
    res = requests.request(**request_data)
    logging.info(f"2.发送HTTP请求，响应文本为:{res.text}")
    return res


def send_database_request(sql, index=0):  # 发送数据库请求;这一步有时候不是必须的，所以不用加step方法
    conn = pymysql.Connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        charset="utf8",
        # autocommit=True  # 自动提交
    )
    cur = conn.cursor()
    # 执行语句
    cur.execute(sql)
    result = cur.fetchone()  # 返回的是一行元组数据();要取用时需要用result[0]
    # 关闭游标和连接
    cur.close()
    conn.close()
    return result[index]
