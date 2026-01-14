#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/10 17:42
# @Author : LYH
# @File : get_keywords.py
# @IDE : PyCharm

"""
    对jsonpath进行二次封装，优化使用方式，简化上手难度，增加异常处理
    面相对象方式进行封装
"""
import logging

import jsonpath


class GetKeywords:

    @staticmethod
    def get_keyword(data, name, index=0):
        """
        获取jsonpath的值;获取json数据的一个数据
        :param data: json数据
        :param name: 需要提取的名称
        :param index: 索引，默认是0
        :return: jsonpath最终提取的的值
        """
        try:
            result = jsonpath.jsonpath(data, f"$..{name}")[index]
        except Exception as e:
            # 如果语法报错，返回False(跟jsonpath传入path路径时报错处理方式保持一致)
            result = False
        if result is False:
            logging.error(f"jsonpath提取失败：原本提取的元数据是{data},提取的值是{name}")
        else:
            return result

    @staticmethod
    def get_keywords(data, name):
        """
        获取提取的多个数据
        :param data: json数据
        :param name: 需要提取的名称
        :return:jsonpath最终提取的的值
        """
        try:
            result = jsonpath.jsonpath(data, f"$..{name}")
        except Exception as e:
            # 如果语法报错，返回False(跟jsonpath传入path路径时报错处理方式保持一致)
            result = False
        if result is False:
            logging.error(f"jsonpath提取失败：原本提取的元数据是{data},提取的值是{name}")
        else:
            return result
