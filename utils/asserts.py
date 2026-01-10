#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 22:45
# @Author : LYH
# @File : asserts.py
# @IDE : PyCharm

"""断言工具"""
import logging
import allure
import jsonpath
from utils.send_request import send_database_request


@allure.step("3.HTTP响应断言")
def http_assert(case, res):  # http响应断言
    if case["check"]:
        result = jsonpath.jsonpath(res.json(), case["check"])[0]  # 通过jsonpath去取断言值，excel中校验字段填的就是jsonpath的值
        logging.info(f"3.HTTP响应断言内容：实际结果({result}) == 预期结果({case['expected']})")
        assert result == case["expected"]
    else:  # 如果check字段不存在（为空），直接通过字符串判断，预期结果是否在实际结果里面
        logging.info(f"3.HTTP响应断言内容：预期结果({case['expected']}) in 实际结果({res.text})")
        assert case["expected"] in res.text


# @allure.step("3.数据库响应断言") ##这里不能用函数外置方法，一旦使用，无论也没有断言数据，都会显示这个步骤
def database_assert(case):  # 数据库断言
    if case["sql_check"] and case["sql_expected"]:  # 只有检查项和断言内容同时有值的时候才开始断言
        with allure.step("3.数据库响应断言"):  # 需要使用函数内方法
            result=send_database_request(case["sql_check"])
            logging.info(f"3.数据库响应断言内容：实际结果({result}) == 预期结果({case['sql_expected']})")
            assert result == case["sql_expected"]
