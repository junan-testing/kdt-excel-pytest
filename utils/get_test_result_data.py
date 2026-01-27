#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/18 01:09
# @Author : LYH
# @File : get_test_result_data.py
# @IDE : PyCharm

"""
    获取测试报告的结果数据；便于发送消息通知时引用
"""
import os
import json
from config.config import *

# 1.测试结果的数据在哪里
# 在测试报告文件夹内

# 2.如何获取测试报告的数据？
# 3.测试报告html的格式是怎么生成的
# 首先生成的是json格式的报告，然后通过allure generate,再生成html格式的测试报告
# 也就是说原始数据是在json格式里面的
# html的报告不好获取，但是json格式我们可以处理


## 原有逻辑
# # json测试结果存放的目录
# result_dir = "../report/json_report"
#
# names = os.listdir(result_dir)  # 获取目录下的所有文件名
#
# # 定义一个字典：键是通过或失败，值是个数;统计用例执行情况
# result = {
#     "passed": 0,
#     "failed": 0,
#     "unknown": 0
# }
#
# for name in names:
#     if name.endswith("result.json"):  # 判断文件名是否以result.json结尾
#         # 读取json文件
#         with open(result_dir + "/" + name, "r", encoding="utf-8") as file:
#             data = json.load(file)
#             # 获取字典里用例的通过状态；
#             # 这里用get方式要好过data["status"]，因为如果get找不到会返回None,而另一种方式会报错
#             # 而且get方式获取不到的话，还可以指定返回的默认值(如下：指定默认值为unknow)
#             print(data.get("status", "unknow"))
#
#             # 判断是成功还是失败，还是未知
#             if data.get("status", "unknow") == "passed":
#                 result["passed"] += 1
#             elif data.get("status", "unknow") == "failed":
#                 result["failed"] += 1
#             else:
#                 result["unknown"] += 1
# print(result)

from collections import defaultdict  # 快速创建默认字典的库


# def get_test_result_data():
#     # 因为json_report下的所有数据是没有进行合并去重操作的，所以可能存在数据不准确的问题
#     names = os.listdir(report_path)  # 获取目录下的所有文件名
#     # 结果统计；
#     # defaultdict是带默认值的字典
#     # defaultdict(int):如果键不存在,会自动创建这个键,并把默认值设为int(),也就是0
#     result = defaultdict(int)  # 创建一个默认字典，这个默认字典里面默认int的类型，默认值是0
#     for name in names:
#         if name.endswith("result.json"):  # 判断文件名是否以result.json结尾
#             # 读取json文件
#             with open(os.path.join(report_path, name), "r", encoding="utf-8") as file:
#                 data = json.load(file)
#                 result[data.get("status", "unknow")] += 1
#     return result


def get_test_result_data():
    """
        通过读取html报告目录下面的summary.json来获取最终的概览数据
    """
    summary_path = get_report_path()
    with open(summary_path, "r", encoding="utf-8") as file:
        summary = json.load(file)
        return summary.get("statistic")


if __name__ == '__main__':
    print(get_test_result_data())
