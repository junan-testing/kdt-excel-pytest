#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/16 23:33
# @Author : LYH
# @File : extractor.py
# @IDE : PyCharm

import allure
import logging
from utils.get_keywords import GetKeywords
from utils.send_request import send_database_request
from utils.regex import *

"""
    数据提取
"""


class Extractor(object):
    """抽象基类提取器"""

    # 1.观察各个函数的参数
    def __init__(self, case, all_vars):
        """所有的方法都需要的参数"""
        self.case = case
        self.all_vars = all_vars

    def extract(self, res=None):  # 因为数据库提取是不需要res的，所以这里给个默认参数即可
        raise NotImplementedError("所有的子类必须实现extract方法")

    def log_extraction(self, extraction_type, data):
        """日志打印抽离"""
        logging.info(f"4.{extraction_type}, 根据{data}提取数据, 此时全局变量为: {self.all_vars}")

    def add_to_all_vars(self, key, value):
        """把数据存入到全局变量"""
        if key in self.all_vars:
            logging.error(f"提取器：全局变量内的{key}已经存在，目前是替换值")
        self.all_vars[key] = value

    def eval_data(self, data_str):
        """三目运算"""
        """eval封装"""
        try:
            return eval(data_str) if isinstance(data_str, str) else None
        except Exception as e:
            logging.error(
                f"提取器使用eval时抛出异常，数据是{data_str}，异常是：{e}。请检查Excel内数据是否按照字典的格式书写")


class JsonExtractor(Extractor):
    """JSON提取类"""

    @allure.step("4.JSON提取")
    def extract(self, res):  # 因为继承的父类里面已经初始化了all_vars和case,所以json提取器传入一个res即可
        if self.case["jsonExData"]:
            # 需要把 jsonExData 的 key, value 拆开
            for key, value in self.eval_data(self.case["jsonExData"]).items():
                value = GetKeywords.get_keyword(res, value)  # 这样value在提取时就不用写$..了
                self.add_to_all_vars(key, value)
            self.log_extraction("JSON提取", self.case["jsonExData"])

    """
    #JSON提取原逻辑
    def json_extractor(case, all, res):
        if case["jsonExData"]:
            with allure.step("4.JSON提取"):
                # 首先要把 jsonExData 的 key, value 拆开
                for key, value in eval(case["jsonExData"]).items():
                    # value = jsonpath.jsonpath(res.json(), value)[0] #原有逻辑换成了jsonpath封装后的逻辑
                    value = GetKeywords.get_keyword(res, value)  # 这样value在提取时就不用写$..了
                    # print(key)
                    # print(value)
                    all[key] = value
                    # print(all)
                logging.info(f"4.JSON提取, 根据{case['jsonExData']}提取数据, 此时全局变量为: {all}")
    """


class DatabaseExtractor(Extractor):
    """数据库提取类"""

    @allure.step("4.数据库内容提取")
    def extract(self):
        if self.case["sqlExData"]:
            for key, value in self.eval_data(self.case["sqlExData"]).items():
                value = send_database_request(value)
                self.add_to_all_vars(key, value)
            self.log_extraction("数据库内容提取", self.case["sqlExData"])

    """
    # 数据库提取原有逻辑
    def database_extractor(case, all):
        # 数据库提取;这里用的值是示例的值，无实际意义
        if case["sqlExData"]:
            with allure.step("4.数据库内容提取"):
                for key, value in eval(case["sqlExdata"]).items():
                    all[key] = send_database_request(value)
                logging.info(f"4.数据库内容提取，根据{case['sqlExdata']}提取数据，此时全局变量为:{all}")
    """


class ReExtractor(Extractor):
    """正则提取类"""

    @allure.step("4.正则提取")
    def extract(self, res):  # 需要传入res
        if self.case["reExData"]:
            for key, value in self.eval_data(self.case["reExData"]).items():
                v = re_match_value(str(res), value)  # 调用regex.py里面的正则,0表示获取第一个，1表示获取第二个
                self.add_to_all_vars(key, v)
            self.log_extraction("正则内容提取", self.case["reExData"])

    """
    #正则提取器原有逻辑
    def re_extractor(case, all, res):
        # 正则提取器
        if case["reExData"]:
            with allure.step("4.正则提取"):
                for key, value in eval(case["reExData"]).items():
                    # value是一个正则表达式
                    # re.findall(value,str(res))取的是全部，有时候不确定要取的数据是第几个，所以用findall不太好
                    v = re_match_value(str(res), value, index=1)  # 把提取出来的值放到全局变量中
                    all[key] = v
                    logging.info(f"4.正则内容提取，根据{case['reExData']}提取数据，此时全局变量为:{all}")    
    """


def perform_extractions(case, all_vars, response):
    """
    执行提取器的入口"
    :param case: 测试用例数据
    :param all_vars: 全局变量
    :param response: 接口返回结果-json
    :return:
    """
    # 实例化; 创建一个列表，里面是所有提取器的类的实例化对象
    extractions = [
        JsonExtractor(case, all_vars),
        DatabaseExtractor(case, all_vars),
        ReExtractor(case, all_vars)
    ]

    # 遍历对象
    for extractor in extractions:
        try:
            # 判断对象是正则提取还是json提取还是sql提取
            # 正则提取和json提取都需要传入response
            if isinstance(extractor, JsonExtractor) or isinstance(extractor, ReExtractor):
                extractor.extract(response)
            elif isinstance(extractor, DatabaseExtractor):
                extractor.extract()
        except Exception as e:
            logging.error(f"在执行{type(extractor).__name__}时，发生错误：{e}")  # 获取执行对象类的名称;例如：type(1).__name__ 返回结果是int


