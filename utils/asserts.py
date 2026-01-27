#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 22:45
# @Author : LYH
# @File : asserts.py
# @IDE : PyCharm

"""断言工具"""
import pytest
import logging
import allure
from utils.base_assert import MainAsserts
from utils.get_keywords import GetKeywords
from utils.send_request import send_database_request
from abc import ABC, abstractmethod


class DataAssert(ABC):  # 定义一个基类；把基类抽象出来，规定子类必须实现的方法
    @abstractmethod
    def http_assert(self, case, res):
        pass


class BaseSqlAssert(ABC):
    @abstractmethod
    def database_assert(self, case):
        pass


class SingleAssert(DataAssert):  # 单个断言
    @allure.step("3.HTTP响应断言")
    def http_assert(self, case, res):  # http响应断言;单字段断言
        if case["check"]:
            # result = jsonpath.jsonpath(res.json(), case["check"])[0]  # 通过jsonpath去取断言值，excel中校验字段填的就是jsonpath的值
            # 状态码：200 404 302 500 502
            # 补分接口：重定向 302
            result = GetKeywords.get_keyword(res, case["check"])
            logging.info(f"3.HTTP响应断言内容：实际结果({result}) == 预期结果({case['expected']})")
            assert result == case["expected"]
        else:  # 如果check字段不存在（为空），直接通过字符串判断，预期结果是否在实际结果里面
            logging.info(f"3.HTTP响应断言内容：预期结果({case['expected']}) in 实际结果({str(res)})")
            # 因为返回的res现在是一个字典，没有text的方法
            # 因此这里把返回的字典转成字符串类型，进行断言判断
            assert case["expected"] in str(res)


class MultipleAssert(DataAssert):  # 多重断言
    @allure.step("3.多重响应断言")
    def http_assert(self, case, res):
        if case["check"]:
            MainAsserts(case, res).main_assert()
            # for key, value in eval(case["check"]).items():
            #     # value就是预期结果
            #     result = GetKeywords.get_keyword(res, key) #返回是字符串类型
            #     # 用in包含更适合对文本一类的内容进行模糊断言,但不能对int类型做判断
            #     logging.info(f"3.多重HTTP响应断言内容：预期结果({value}) in 实际结果({self.__result})")
            #     pytest.assume(result == value)


def obj_processor(case):  # 对象处理
    """
    对象处理，根据传入的case的不同，来返回不同的对象
    :param case: 读取到的测试用例数据
    :return: 对象
    """
    try:
        # 可能出现异常的代码
        eval(case["check"])
    except:
        # 出现异常之后，表示断言不是字典，因此走老逻辑
        # 返回单个断言的对象
        return SingleAssert()
    else:
        # 没有出现异常，表示可以转成字典，走多重断言的逻辑
        return MultipleAssert()


def http_assert(case, res):
    """
        真正的调用逻辑，后续无论怎么新增http返回值的断言，都是调用这个函数
        :param case: 测试用例
        :param res: 返回结果
        :return:
    """
    # obj_processor(case)返回的是对象，那么我们就可以调用对象里面的方法
    obj_processor(case).http_assert(case, res)


class SingleSqlAssert(BaseSqlAssert):
    # @allure.step("3.数据库响应断言") ##这里不能用函数外置方法，一旦使用，无论也没有断言数据，都会显示这个步骤
    def database_assert(self, case):  # 数据库断言
        if case["sql_check"] and case["sql_expected"]:  # 只有检查项和断言内容同时有值的时候才开始断言
            with allure.step("3.数据库响应断言"):  # 需要使用函数内方法
                result = send_database_request(case["sql_check"])
                # 下面这种断言的预期结果需要写成字典格式，不友好
                # logging.info(f"3.数据库响应断言内容：实际结果({result}) == 预期结果({case['sql_expected']})")
                # assert str(result) == case["sql_expected"]
                logging.info(f"3.数据库响应断言内容：预期结果({case['sql_expected']}) in 实际结果({result}))")
                assert case["sql_expected"] in str(result)


class MultipleSqlAssert(BaseSqlAssert):
    def database_assert(self, case):  # 数据库多重断言
        if case["sql_check"] and case["sql_expected"]:  # 只有检查项和断言内容同时有值的时候才开始断言
            with allure.step("3.数据库响应断言"):  # 需要使用函数内方法
                sql_check = eval(case["sql_check"])  # 元组
                sql_expected = eval(case["sql_expected"])  # 元组
                for sql, expected in zip(sql_check, sql_expected):
                    result = send_database_request(sql)
                    logging.info(f"3.数据库多重响应断言内容：预期结果({expected}) in 实际结果({result}))")
                    pytest.assume(expected in str(result), f"实际结果：{result}，预期结果：{expected}")


def obj_sql_processor(case):
    """
    对象处理，根据传入的case的不同，来返回不同的对象
    :return:
    """
    try:
        eval(case["sql_check"])
    except:
        return SingleSqlAssert()
    else:
        return MultipleSqlAssert()


def database_assert(case):
    """
    database数据库真正的断言逻辑
    :param case: 测试用例
    :return:
    """
    obj_sql_processor(case).database_assert(case)
