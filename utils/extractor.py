#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 23:33
# @Author : LYH
# @File : extractor.py
# @IDE : PyCharm
import logging

import allure
import jsonpath

from utils.send_request import send_database_request

"""
    数据提取
"""


# def json_extractor(case, all, res):
#     # json提取
#     if case["jsonExData"]:
#         with allure.step("4.JSON提取"):
#             # 首先要把case["jsonExdata"]中的key和value拆开，然后进行jsonpath获取，最后再传入全局all字典中
#             for key, value in eval(case["jsonExdata"]).items():
#                 all[key] = jsonpath.jsonpath(res.json(), value)[0]
#             logging.info(f"4.JSON提取，根据{case['jsonExdata']}提取数据，此时全局变量为:{all}")

def json_extractor(case, all, res):
    if case["jsonExData"]:
        with allure.step("4.JSON提取"):
            # 首先要把 jsonExData 的 key, value 拆开
            for key, value in eval(case["jsonExData"]).items():
                value = jsonpath.jsonpath(res.json(), value)[0]
                # print(key)
                # print(value)
                all[key] = value
                # print(all)
            logging.info(f"4.JSON提取, 根据{case['jsonExData']}提取数据, 此时全局变量为: {all}")

def database_extractor(case, all):
    # 数据库提取;这里用的值是示例的值，无实际意义
    if case["sqlExData"]:
        with allure.step("4.数据库内容提取"):
            for key, value in eval(case["sqlExdata"]).items():
                all[key] = send_database_request(value)
            logging.info(f"4.数据库内容提取，根据{case['sqlExdata']}提取数据，此时全局变量为:{all}")