#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/17 16:30
# @Author : LYH
# @File : regex.py
# @IDE : PyCharm

"""正则表达式处理方法"""
import re


# 需要单独写一个方法/函数来处理正则表达式
def re_match_value(string, pattern, index=0):
    """
    正则表达式提取值
    :param string: 字符串
    :param pattern: 正则表达式
    :param index: 获取第几个值，默认是0
    :return: 匹配到的值
    """
    # matches = []  # 存放列表
    # for match in re.finditer(pattern, string): #迭代对象
    #     matches.append(match.group())
    matches = [match.group(1) for match in re.finditer(pattern, string)]  # 列表推导式简化步骤
    return matches[index]


if __name__ == '__main__':
    str1 = str({'status_code': 200, 'json_data': {'code': 200, 'id': '2012017849282990080'}, 'response_time': 23.05})
    pa=r"'id': '(.*?)'"

    print(re_match_value(str1,pa))
