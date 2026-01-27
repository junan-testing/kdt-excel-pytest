#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/27 15:44
# @Author : LYH
# @File : run_mock_server.py
# @IDE : PyCharm
"""mock服务入口"""

from mock_server.app import app

if __name__ == '__main__':
    app.run(debug=True)
