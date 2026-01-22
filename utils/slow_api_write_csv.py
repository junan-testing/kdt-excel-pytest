#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/21 00:08
# @Author : LYH
# @File : slow_api_write_csv.py
# @IDE : PyCharm

"""慢接口写入csv文件"""

import csv
import os
from csv import DictWriter
from datetime import datetime
from config.config import slow_api_path


class ApiLogger(object):
    def __init__(self, filename=slow_api_path):
        self.filename = filename
        self.fieldnames = ["timestamp", "url", "method", "params", "data", "json", "response_time"]
        # 判断文件不存在或者文件里面的字符是0个的时候去写入表头
        if not os.path.exists(self.filename) or os.stat(self.filename).st_size == 0:
            with open(self.filename, 'a', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=self.fieldnames)
                writer.writeheader()

    def log_request(self, url, method, params, data, json, response_time):
        if response_time >= 100: #慢接口定义，假设我这里定义慢接口是响应时间大于100ms(具体根据公司实际情况去写)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            request_data = {
                "timestamp": timestamp,
                "url": url,
                "method": method,
                "params": params,
                "data": data,
                "json": json,
                "response_time": response_time
            }
            with open(self.filename, 'a', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=self.fieldnames)
                writer.writerow(request_data)  # 遇到一个慢接口才会写入一条，所以这里不用writerows


if __name__ == '__main__':
    ApiLogger()
