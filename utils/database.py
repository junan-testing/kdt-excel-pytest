#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/11 00:07
# @Author : LYH
# @File : database.py
# @IDE : PyCharm
import os

import pymysql
from pymysql.cursors import DictCursor
from apiException.custom_exception import *
from utils.config_parser import GetConfig
import logging
from utils.decorator import singleton


@singleton
class Database:
    def __init__(self):
        # 因为只在类里面使用，将这个变量设为私有属性
        self.__db = self.__get_conn()

    @staticmethod
    def __get_conn():
        # 创建连接对象的方法
        # __data = GetConfig().get_database_data("test_database")  # 拿到数据库配置信息
        # print(os.environ)
        __data = eval(os.environ["DATABASE"])  # 拿过来的环境变量是字符串，需要转成字典
        # print(__data)
        try:
            conn = pymysql.Connect(
                # host=DB_HOST,
                # port=DB_PORT,
                # database=DB_NAME,
                # user=DB_USER,
                # password=DB_PASSWORD,
                # charset="utf8",
                **__data,
                autocommit=True
            )
            return conn
        except Exception as e:
            logging.error(f"数据库连接失败，错误异常是：{e}")
            raise DatabaseException()

    def get_one(self, sql):
        if self.__db:
            try:
                # 执行sql，需要返回值--查询
                with self.__db.cursor(DictCursor) as cur:
                    cur.execute(sql)
                    return cur.fetchone()
            except Exception as e:
                logging.error(f"数据库查询失败，错误异常是：{e}")
                raise GetDatabaseException()

    def execute_sql(self, *sqls):  # *参数，表示不定传参，打包成一个元组
        if self.__db:
            try:
                # 执行sql，不需要返回值--删除，修改
                with self.__db.cursor(DictCursor) as cur:
                    for sql in sqls:
                        cur.execute(sql)
                    # print(f"受影响行数：[{self.__db.affected_rows()}]行")
            except Exception as e:
                logging.error(f"数据库修改/删除异常，错误异常是：{e}")
                raise ExecuteSqlException()

    def close(self):
        """关闭数据库连接的方法"""
        self.__db.close()

    # 配合with使用的，在with执行的时候调用
    def __enter__(self):
        return self

    # 配合with使用的，在退出with代码块的时候调用
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


if __name__ == '__main__':
    os.environ[
        "DATABASE"] = '{"host": "192.168.10.164", "port": 3306, "database": "xingyun", "user": "root", "password": "123456"}'
    db = Database()  # 报错的原因是环境变量没有DATABASE的值
    print(db.get_one("select * from base_data_store_center"))
    # print(db.get_one("select name from base_data_store_center where code='test_ck_03';"))

    # print(Database().get_one("select name from base_data_store_center where code='test_ck_04';"))
    # sql1 = "select * from tbl_shop"
    # sql2 = "select * from tbl_shop"
    # db.execute_sql(sql1, sql2)

    SQL1 = "delete from base_data_store_center where code like 'test_ck_%';"
    SQL2 = """delete from op_logs where extra like '{"code":"test_ck_%';"""
    db.execute_sql(SQL1)
    db.execute_sql(SQL2)
