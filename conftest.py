#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/14 17:19
# @Author : LYH
# @File : conftest.py
# @IDE : PyCharm

"""
    根据实际需要编写具体的胶水文件函数
"""
import os
import pytest
from config.config import *
from utils.database import Database
from utils.config_parser import GetConfig


@pytest.fixture(scope="session", autouse=True)
def destroy_data():
    print("初始化数据")
    yield
    Database().execute_sql(SQL1, SQL2)  # 销毁全部测试数据
    # sqls = [
    #     SQL1,SQL2
    # ]
    # print("\n" + "-" * 60)
    # print("\n销毁全部数据")
    # conn = pymysql.Connect(
    #     host=DB_HOST,
    #     port=DB_PORT,
    #     database=DB_NAME,
    #     user=DB_USER,
    #     password=DB_PASSWORD,
    #     charset="utf8",
    #     autocommit=True  # 自动提交
    # )
    # cur = conn.cursor()
    # # 执行语句
    # for sql in sqls:
    #     cur.execute(sql)
    # print(f"受影响行数：[{conn.affected_rows()}]行")
    # # 关闭游标和连接
    # cur.close()
    # conn.close()


# 通过os来进行环境变量的设置
# 通常用于动态的添加命令行参数之后去设置全局变量或者环境配置
def pytest_configure(config):
    env = config.getoption("env")  # 获取参数传进来的值
    os.environ["ENV"] = env  # environ表示环境变量
    # print(env)
    cfg = GetConfig()

    # 根据传进来的不同的参数读取配置文件，设置不同的环境变量
    # 环境变量必须是字符串，不能是字典
    if env == "test":
        os.environ["URL"] = cfg.get_base_url("test_base_url")
        os.environ["DATABASE"] = str(cfg.get_database_data("test_database"))
    elif env == "sting":
        os.environ["URL"] = cfg.get_base_url("sting_base_url")
        os.environ["DATABASE"] = str(cfg.get_database_data("sting_database"))
    elif env == "prod":
        os.environ["URL"] = cfg.get_base_url("prod_base_url")
        os.environ["DATABASE"] = str(cfg.get_database_data("prod_database"))
    else:
        pass
    # print(os.environ)


# 该钩子函数在 conftest.py 文件中定义
# 通过 parser.addoption()方法来注册新的命令行参数
# 注册的参数可以通过 config.getoption()来获取
# 这个钩子函数在pytets里面的作用是可以允许用户再运行测试时添加自定义的命令行参数。
def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="test",
        help="运行时的环境配置参数(test、sting、prod)"
    )
# --env   新的命令行选项的名字
# action="store",  当前选项被提供的时候，值应该存储起来
# default="test",  如果命令行没有传 --env 这个参数，那么就使用默认
# help="运行时的环境配置参数"  提供的选项的帮助信息，在pytest --help的时候会提示
