#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/19 15:50
# @Author : LYH
# @File : config_parser.py
# @IDE : PyCharm

"""配置文件解析"""

import configparser
from config.config import env_ini_path, message_ini_path
from utils.decorator import singleton

# 单例模式
# 该类属于文件操作的类，在读取mysql配置文件，消息通知文件都会使用到
# 可以考虑单例模式

@singleton
class GetConfig:
    def __init__(self):
        self.cfg = configparser.ConfigParser()

    def get_database_data(self, database):
        """获取mysql配置文件所有的节点和值"""
        self.cfg.read(env_ini_path, encoding="utf-8")
        # 方便后续数据库方法拆包调用
        # # 基础知识实现将拿到的数据转换成字典
        # data = {}
        # for i in self.cfg.items("mysql"):
        #     data[i[0]] = i[1]
        # print(data)
        # dict函数更方便快捷；如果想要使用这种方式，必须是[(),()] ;列表嵌套元组的方式
        data = dict(self.cfg.items(database))
        data["port"] = int(data["port"])  # 端口号必须要是int类型，否则数据库连接会报错
        return data

    def get_base_url(self, url):
        """获取环境基准地址"""
        self.cfg.read(env_ini_path, encoding="utf-8")
        data = dict(self.cfg.items(url))
        return data["base_url"]  # 只有一个值，直接返回url即可

    # 以下为什么会写这么多的(消息通知)方法，而不是写一个方法来返回所有的配置
    # 1.因为在公司内部实际情况不会有这么多的消息通知方式，一般只有一种
    # 2.我们写方法的时候原则上来讲，为了代码的低耦合，尽量一个方法实现一个功能
    def get_message_dingding(self):
        """获取钉钉消息通知相关的配置"""
        self.cfg.read(message_ini_path, encoding="utf-8")
        data = dict(self.cfg.items("dingding"))
        return data

    def get_message_wechat(self):
        """获取企业微信消息通知相关的配置"""
        self.cfg.read(message_ini_path, encoding="utf-8")
        data = dict(self.cfg.items("wechat"))
        data["headers"] = eval(data["headers"])  # 通过eval()函数将字符串转换成字典
        return data

    def get_message_email(self):
        """获取邮件消息通知相关的配置"""
        self.cfg.read(message_ini_path, encoding="utf-8")
        data = dict(self.cfg.items("email"))
        data["recipients"] = eval(data["recipients"])  # 通过eval()函数将字符串转换成列表
        return data

    def get_message_report_path(self):
        """获取测试报告相关的配置"""
        self.cfg.read(message_ini_path, encoding="utf-8")
        data = dict(self.cfg.items("report"))
        return data


if __name__ == '__main__':
    c1 = GetConfig()
    # print(c1.get_message_dingding())
    # print(c1.get_message_wechat())
    # print(c1.get_message_email())
    # print(c1.get_message_report_path())
    print(c1.get_base_url("test_base_url"))
    print(c1.get_database_data("test_database"))
