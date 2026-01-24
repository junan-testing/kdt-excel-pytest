#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/21 19:41
# @Author : LYH
# @File : decorator.py
# @IDE : PyCharm
"""用于存放项目的各种装饰器方法和类"""

from collections import defaultdict
from operator import itemgetter
from utils.http_requester import HttpRequester


# 分组排序装饰器
def group_sort_decorator(func):
    """
    实现对测试用例进行分组排序的装饰器
    :param func: read_excel函数
    :return:
    """

    def wrapper():
        data = func()
        grouped_data = defaultdict(list)

        # 遍历了excel读取出来的数据，然后根据story字段(作为key)进行分组
        for story in data:
            grouped_data[story["story"]].append(story)  # 最后输出是一个字典，key是story字段，value是列表
        # sorted_group_data = {}
        # for story, item in group_data.items():
        #     sorted_group_data[story] = sorted(item, key=itemgetter("order"))  # 对列表进行排序
        # 上方代码优化成字典推导式
        sorted_grouped_data = {story: sorted(item, key=itemgetter("order")) for story, item in grouped_data.items()}
        # 把数据结构还原为原始的read_excel函数返回的数据结构
        res_data = []
        for value in sorted_grouped_data.values():
            res_data.extend(value)  # extend;将一个可迭代对象（如列表、元组、字符串）的所有元素逐一添加到当前列表末尾
        return res_data

    return wrapper


# 数据库连接、文件操作，单例模式装饰器
def singleton(cls):
    """
    单例模式装饰器
    :param cls:需要实现单例模式的类
    :return:单例对象
    """
    instance = {}

    def get_instance(*args, **kwargs):
        if cls not in instance:
            instance[cls] = cls(*args, **kwargs)
        return instance[cls]

    return get_instance


# 使用装饰器简化调用方式
# send_request的装饰器
def http_request_wrapper(func):
    def wrapper(*args, **kwargs):
        data = func(*args, **kwargs)
        return HttpRequester().send_request(**data)

    return wrapper
