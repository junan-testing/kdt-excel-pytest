#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/20 15:36
# @Author : LYH
# @File : path_manage.py.py
# @IDE : PyCharm

"""路径管理;该文件处理所有的需要管理的路径"""
from datetime import datetime
import os


def root_path():
    root_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/")
    return root_path


def get_excel_file():
    """获取excel文件路径"""
    return root_path() + "/data/测试用例完整版.xlsx"


def get_report_path():
    """获取测试报告的json路径"""
    return root_path() + "/report/html_report/widgets/summary.json"


def get_env_path():
    """获取环境配置文件路径"""
    return root_path() + "/config/environment.ini"


def get_msg_path():
    """获取消息通知配置文件路径"""
    return root_path() + "/config/message.ini"


def get_slow_api_path():
    """慢接口存放路径"""
    name = datetime.now().strftime("%Y-%m-%d %H_%M_%S")
    return root_path() + f"/slow_api/{name}api_request.csv"


def get_mock_data_path():
    """mock数据存放路径"""
    return root_path() + "/mock_server/mock_data.json"


if __name__ == '__main__':
    print("=" * 100)
    print(root_path())
    print(get_excel_file())
    print(get_report_path())
    print(get_env_path())
    print(get_msg_path())
    print(get_slow_api_path())
    print(get_mock_data_path())
