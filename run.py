#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/13 18:26
# @Author : LYH
# @File : run.py
# @IDE : PyCharm
import os

# --alluredir ./report/test

import pytest

if __name__ == "__main__":
    pytest.main(["-vs", "./testcases/test_runner.py", "--alluredir", "./report/json_report", "--clean-alluredir"])
    os.system("allure generate ./report/json_report -o ./report/html_report --clean")
