#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/14 17:19
# @Author : LYH
# @File : conftest.py
# @IDE : PyCharm

"""
    根据实际需要编写具体的胶水文件函数
"""
import logging
import os
import pytest
from config.config import *
from utils.database import Database
from utils.config_parser import GetConfig


# @pytest.fixture(scope="session", autouse=True)
# def destroy_data():
#     logging.info("5555555555555555555555555555555555")
#     yield
#     logging.info("6666666666666666666666666666666666666")
#     # 使用with的方法，方便关闭连接对象
#     with Database() as db:
#         db.execute_sql(SQL1, SQL2)


def pytest_sessionfinish(session):
    logging.info("开始执行最后的清理数据的工作！！！")
    # 判断不存在teardown_executed属性的时候，也就是没有执行过的时候来执行代码
    # hasattr：内置函数，检查对象是否具有指定的属性
    # session.config：pytest框架中的一个配置对象，包含会话相关的所有配置信息
    # teardown_executed：属性名，只要执行清理工作就会有这个属性名
    if not hasattr(session.config,"teardown_executed"):
        with Database() as db:
            db.execute_sql(SQL1, SQL2)
        session.config.teardown_executed = True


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
    # print(os.environ)

    #设置mock环境
    os.environ["MOCK_URL"] = cfg.get_base_url("mock_url")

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

# 测试用例执行之后，会执行这个方法; 作用是收集测试用例完成之后对测试用例进行修改和操作。
def pytest_collection_modifyitems(config, items):
    # config:pytest的配置信息，比如命令行参数，插件配置
    # items：测试用例列表，每个元素都是pytest.item对象，表示一个具体的测试用例
    # print(1111111111111)
    # print(config.getoption("--env")) # 输出结果是传入的环境参数test,跟pytest_configure方法类似
    # print(items)
    for item in items:
        # print(item)
        # print(item.name)
        # item.callspec.params.get("case", {}) 是用来获取当前测试用例通过 @pytest.mark.parametrize
        # 传入的参数中，名为 "case" 的那个参数值；如果没传，就返回空字典 {}
        case = item.callspec.params.get("case", {})
        # print(case)
        # 拿到测试用例的每个状态
        # print(case.get("is_true"))

        # 判断is_true为False的时候跳过测试
        if not case.get("is_true"):
            item.add_marker(pytest.mark.skip(reason="标记为跳过的测试用例"))  # 添加标记
        # print(case.get("reruns")) #打印重试次数进行调试
        # 判断失败重试的次数，大于0的时候去进行重试
        if case.get("reruns") > 0:
            item.add_marker(pytest.mark.flaky(reruns=case.get("reruns")))

