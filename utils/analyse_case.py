#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 19:20
# @Author : LYH
# @File : analyse_case.py
# @IDE : PyCharm

"""
解析测试用例
"""
import logging
import os

import allure
from utils.data_preprocessor import *


@allure.step("1.解析请求数据")
def analyse_case(case):
    method = case["method"]
    # url = BASE_URL + case["path"]
    # if case["is_mock"]:
    #     url = os.environ["MOCK_URL"] + case["path"]
    # else:
    #     url = os.environ["URL"] + case["path"]  # 环境变量拿过来的url

    #判断is_mock字段是否是true，如果是true,就获取环境变量中mock_url的地址，否则，获取环境变量基准地址
    url = os.environ["MOCK_URL"] + case["path"] if case["is_mock"] else os.environ["URL"] + case["path"]  # 环境变量拿过来的url
    headers = eval(case["headers"]) if isinstance(case["headers"], str) else None
    params = eval(case["params"]) if isinstance(case["params"], str) else None
    data = eval(case["data"]) if isinstance(case["data"], str) else None
    json = eval(case["json"]) if isinstance(case["json"], str) else None
    files = eval(case["files"]) if isinstance(case["files"], str) else None

    request_data = {
        "method": method,
        "url": url,
        "headers": headers,
        "params": params,
        "data": data,
        "json": json,
        "files": files,
    }
    logging.info(f"1.解析请求数据，请求数据为:{request_data}")
    allure.attach(f"{request_data}", name="解析数据结果")
    return request_data
