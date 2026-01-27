#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/13 18:26
# @Author : LYH
# @File : run.py
# @IDE : PyCharm
import logging
import os
import pytest
from utils.send_message import send_message
import sys

# --alluredir ./report/test


if __name__ == "__main__":
    if len(sys.argv) == 2:  # python3 run.py test ====>> ["run.py","test"]
        env = sys.argv[1]  # test
        if env not in ["prod", "sting", "test"]:
            logging.error('传入的环境变量参数错误，应该是：["prod","sting","test"]')
    else:
        env = "test"  # 默认值
    pytest.main(["-vs", "--setup-show", "./testcases/test_runner.py", "--alluredir", "./report/json_report",
                 "--clean-alluredir", f"--env={env}"])
    os.system("allure generate ./report/json_report -o ./report/html_report --clean")
    send_message(env)  # 报告生成后，发送通知
