#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/13 18:27
# @Author : LYH
# @File : test_runner.py
# @IDE : PyCharm

from jinja2 import Template
import pytest
from utils.allure_utils import allure_init
from utils.analyse_case import analyse_case
from utils.asserts import *
from utils.excel_utils import read_excel
from utils.extractor import json_extractor, database_extractor
from utils.send_request import send_http_request

data = read_excel()


class TestRunner:
    data = read_excel()  # 读测试用例文件中的全部数据, 用属性保存即可
    all = {}  # 提取后的数据需要初始化一个全局的属性来保存, 可以使用 {} 空字典

    @pytest.mark.parametrize("case", data)
    def test_case(self, case):
        all = self.all  # 引用全局变量的all字典
        case = eval(
            Template(str(case)).render(all))  # 先用str()把case转成字符串，Template()和render()才能读取模版进行渲染，最后通过eval()把渲染完成的字符串再转成字典

        # 初始化测试报告
        allure_init(case)

        # 日志输出测试用例的描述信息
        logging.info(f"0.用例ID:{case['id']} 模块:{case['feature']} 场景:{case['story']} 标题:{case['title']}")

        # 核心步骤1: 解析请求数据
        request_data = analyse_case(case)

        # 核心步骤2: 发起请求, 得到响应结果
        res = send_http_request(request_data)

        # 核心步骤3: 处理断言
        # http响应断言
        try:
            eval(case["check"])  # 如果eval可以把check字段转换成字典，说明是多重校验；报错说明是字符串
        except:
            http_assert(case, res)  # 普通断言
        else:
            http_asserts(case, res)  # 多重断言

        # 数据库断言
        database_assert(case)

        # 核心步骤4: 提取
        # json提取
        json_extractor(case, all, res)

        # 数据库提取;这里用的值是示例的值，无实际意义
        database_extractor(case, all)
