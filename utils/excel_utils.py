#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/13 21:02
# @Author : LYH
# @File : excel_utils.py
# @IDE : PyCharm

import openpyxl
from config.config import FILE_PATH, SHEET_NAME
from utils.decorator import group_sort_decorator


# @group_sort_decorator
def read_excel(file_path=FILE_PATH, sheet_name=SHEET_NAME):
    wb = openpyxl.load_workbook(file_path)
    # st = wb.active #获取激活状态的sheet表
    data = []  # 空列表，用于组装字典
    st = wb[sheet_name]  # 获取指定sheet表Sheet1
    key = [cell.value for cell in st[2]]  # 拿表的第二行，生成一个key的列表
    for row in st.iter_rows(min_row=3, values_only=True):   # 从第三行开始拿，只拿值
        dict_data = dict(zip(key, row))
        # 如果读取的is_true字段值是TRUE，则append，否则，不append
        # print(dict_data["is_true"])
        # if dict_data["is_true"]:
        #     data.append(dict_data)
        # 测试用例是否执行放到钩子函数里面去处理（因为要统计失败和跳过等状态的用例，所以Flase状态的用例也要统计进去）
        # 避免读取下面空行：方法一、添加过滤条件，排除全为空的数据行;
        # if any(value is not None for value in dict_data.values()):
        data.append(dict_data)
    wb.close()
    return data


if __name__ == '__main__':
    # print(read_excel())
    # zip([1, 2, 3], ["a", "b", "c"])
    # print(dict(zip([1, 2, 3], ["a", "b", "c"])))

    print(read_excel())
