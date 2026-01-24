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
import requests
from utils.database import Database
from utils.decorator import http_request_wrapper


# @allure.step("2.发送HTTP请求") #因为实际调用是在HttpRequester里面了，所以把步骤放到HttpRequester的里面
@http_request_wrapper
def send_http_request(**request_data):
    return request_data
    # return HttpRequester().send_request(**request_data)
    # res = requests.request(**request_data)
    # response = {
    #     "status_code": res.status_code,
    #     "json_data": res.json(),
    #     "response_time": res.elapsed.total_seconds() * 1000
    # }
    # # 慢接口写入csv文件
    # ApiLogger().log_request(
    #     res.url,
    #     request_data["method"],
    #     request_data["params"],
    #     request_data["data"],
    #     request_data["json"],
    #     response["response_time"]
    # )
    # logging.info(f"2.发送HTTP请求，响应内容为:{response}")
    # return response


def send_database_request(sql):  # 发送数据库请求;这一步有时候不是必须的，所以不用加step方法
    return Database().get_one(sql)
    # conn = pymysql.Connect(
    #     host=DB_HOST,
    #     port=DB_PORT,
    #     database=DB_NAME,
    #     user=DB_USER,
    #     password=DB_PASSWORD,
    #     charset="utf8",
    #     # autocommit=True  # 自动提交
    # )
    # cur = conn.cursor()
    # # 执行语句
    # cur.execute(sql)
    # result = cur.fetchone()  # 返回的是一行元组数据();要取用时需要用result[0]
    # # 关闭游标和连接
    # cur.close()
    # conn.close()
    # return result[index]


if __name__ == '__main__':
    # 报错是因为全局变量里面没有DATABASE
    import os

    os.environ[
        "DATABASE"] = '{"host": "192.168.10.164", "port": 3306, "database": "xingyun", "user": "root", "password": "123456"}'
    print("测试仓库4" in str(send_database_request("select name from base_data_store_center where code='test_ck_04';")))
