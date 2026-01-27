#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/11 07:19
# @Author : LYH
# @File : base_assert.py
# @IDE : PyCharm
import logging

from utils.get_keywords import GetKeywords
import pytest


class BaseAssert:
    """
        封装基础断言内容;
        状态码断言、请求返回数据中的code码断言
    """

    @staticmethod
    def assume_msg(bool_res, result, expected):
        """封装pytest.assume()方便断言定位"""
        assert_msg = f"预期结果：{expected}，实际结果：{result}"
        pytest.assume(bool_res, assert_msg)

    @staticmethod
    def status_code_assert(status_code, result):
        """
        请求状态码的断言
        :param status_code: 预期结果状态码
        :param result: 实际结果
        :return:布尔值
        """
        res = GetKeywords.get_keyword(result, "status_code")
        return res == status_code

    @staticmethod
    def code_assert(code, result):
        """
        接口返回code码断言
        :param code: 预期结果中的code码
        :param result: 实际结果
        :return:布尔值
        """
        res = GetKeywords.get_keyword(result, "code")
        return res == code

    @staticmethod
    def str_assert(check_name, result):
        """
        字符串断言；判断字符串是否存在响应的结果里面
        :param check_name: 预期结果中的str(要检查的字段)
        :param  result: 实际返回值
        :return:布尔值
        """
        return check_name in str(result)  # 判断预期结果中的str是否在接口请求返回数据中

    @staticmethod
    def type_assert(excepted_type, check_name):
        """
        返回值类型断言
        :param check_name: 要检查的字段
        :param excepted_type: 预期结果中的类型
        :return:布尔值
        """
        # isinstance()判断对象是否是一个已知的类型；例如：isinstance(1, int)返回True
        return isinstance(check_name, excepted_type)

    @staticmethod
    def time_assert(response_time, excepted_time):
        """
        响应时间断言
        :param response_time: 响应时间
        :param excepted_time: 预期响应时间
        :return:布尔值
        """
        return response_time <= excepted_time


class MainAsserts(BaseAssert):
    """
        再写一个类调用以上的两个（判断什么情况下调用什么方法）
        并做判断如果需要http状态码，则调用status_code_assert，如果需要接口返回值code码，则调用code_assert
    """

    def __init__(self, case, result):
        # 为什么要变成私有
        # 是否私有和实现逻辑没有任何关系，只是更加符合面向对象封装的思想
        self.__case = case
        self.__result = result

    def main_assert(self):
        for key, value in eval(self.__case["check"]).items():

            if key == "status_code":
                logging.info(f"3.HTTP多重响应断言内容(status_code): 预期结果({value}) in 实际结果({self.__result})")
                self.assume_msg(self.status_code_assert(value, self.__result), self.__result, value)
            if key == "code":
                logging.info(f"3.多重HTTP响应断言内容(code)：预期结果({value}) in 实际结果({self.__result})")
                self.assume_msg(self.code_assert(value, self.__result),self.__result,value)
            if key == "str":
                for v in value:  # 遍历str的元组
                    logging.info(f"3.多重HTTP响应断言内容(str)：预期结果({v}) in 实际结果({self.__result})")
                    self.assume_msg(self.str_assert(v, self.__result),self.__result,v)
            if key == "time":
                response_time = GetKeywords.get_keyword(self.__result, "response_time")  # 实际响应时间
                logging.info(f"3.多重HTTP响应断言内容(time)：预期结果({value}) >= 实际结果({response_time}) ")
                self.assume_msg(self.time_assert(response_time, value),response_time,value)  # 预期响应时间此时就是value的值

            if key == "type":
                # 1.在返回值里面不只是一个字段需要做类型断言
                # type把字典改成一个元组，元组里面可以存放多个字段
                # 2.返回的字段里面，某一个字段，可能有多个值，都需要断言
                for v in value:
                    check_name = v.get("check_name")
                    check_type = v.get("check_type")
                    index = v.get("index")
                    if index == "all":  # 如果索引字段是all,就获取全部数据的列表
                        res_list = GetKeywords.get_keywords(self.__result, check_name)
                        # 列表需要去循环出来，然后放到新的类型列表里面去，然后再逐个判断
                        for res in res_list:
                            logging.info(f"3.HTTP多重响应断言内容(type): 预期结果({check_type}) in 实际结果({res})")
                            self.assume_msg(self.type_assert(check_type, res),res,check_type)

                    if isinstance(index, int):  # 判断索引是不是数字类型，如果是数字就说明不是提取的all
                        # 通过index去获取第几个数据进行断言
                        res = GetKeywords.get_keyword(self.__result, check_name, index)
                        logging.info(f"3.HTTP多重响应断言内容(type): 预期结果({check_type}) in 实际结果({res})")
                        self.assume_msg(self.type_assert(check_type, res),res,check_type)
