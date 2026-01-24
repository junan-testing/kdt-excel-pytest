#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/22 00:50
# @Author : LYH
# @File : http_requester.py
# @IDE : PyCharm

"""
    http请求二次封装
        - 异常处理：之前的实现没有去处理请求可能失败的情况
        - 日志记录：可以把请求的详细的一些日志更加清晰的记录下来
        - 响应解析：尝试解析成json格式的时候如果遇到非json的情况，需要对此进行处理
        - 参数检查：在传递参数的时候需要对必填项的参数进行校验
        - 超时时间：通过requests进行超时时间的设置
"""
import logging
import allure
import requests
import threading
from utils.slow_api_write_csv import ApiLogger


class HttpRequester(object):

    def __init__(self, timeout=3):  # 第二种写法是：timeout=(3, 7)  # (连接超时3s, 读取超时7s)，总超时 ≤10s
        self.__timeout = timeout
        self.__api_logger = ApiLogger()

    def __log_slow_api_async(self, res, request_data, response):
        """
        异步写入慢接口的函数
        :param res:返回结果的原始值
        :param request_data:请求的参数
        :param response:返回结果的组装内容(包含状态码、响应数据、响应时间)
        :return:
        """

        def log():
            self.__api_logger.log_request(res.url, request_data["method"], request_data.get("params"),
                                          request_data.get("data"),
                                          request_data.get("json"), response.get("response_time"))

        threading.Thread(target=log).start()

    @allure.step("2.发送HTTP请求")
    def send_request(self, **request_data):
        """
        提供给外部调用的发起请求的方法，本质发起请求是通过私有方法实现的
        :param request_data:请求需要的字典数据
        :return:请求之后的response
        """
        return self.__send_request(**request_data)

    def __send_request(self, **request_data):
        """
        发起请求的详细逻辑
        :param request_data:请求需要的字典数据
        :return:请求之后的response
        """
        # 必填项参数
        requited_field = ["method", "url"]
        # not all表示判断必填项参数没有在request_data中时
        if not all(field in request_data for field in requited_field):
            raise ValueError(f"http请求缺少必传的参数：{requited_field}")
        # 设置超时时间;setdefault表示如果request_data中没有timeout参数，则设置timeout参数为self.timeout
        request_data.setdefault("timeout", self.__timeout)
        try:
            # 版本1
            # res = requests.request(**request_data)

            # 版本2;实际上requests.request最后也是调用requests.session来请求的。所以版本2更简洁些
            with requests.Session() as session:
                res = session.request(**request_data)
        except requests.RequestException as e:
            logging.error(f"HTTP请求失败，异常是：{e}")
            logging.error(f"HTTP请求失败，请求参数是：{request_data}")
            return {"error": str(e)}  # 返回的目的是：返回给调用方，让调用方知道请求失败了，并且失败的原因是什么
        except Exception as e:
            logging.error(f"发生未知错误，异常是：{e}")
            return {"error": str(e)}
        else:
            # 响应处理，处理如果返回格式不是json的情况，不是json就返回text文本内容
            try:
                data = res.json()
            except ValueError:
                data = res.text

            response = {
                "status_code": res.status_code,
                "json_data": data,  # 从原有的res.json()变成了 data，多了层处理
                "response_time": res.elapsed.total_seconds() * 1000
            }
            ## 慢接口写入csv文件
            # self.__api_logger.log_request(res.url, request_data["method"], request_data["params"], request_data["data"],
            #                               request_data["json"], response["response_time"])

            # 调用异步写入慢接口
            self.__log_slow_api_async(res, request_data, response)

            logging.info(f"2.发送HTTP请求，响应内容为:{response}")
            return response


if __name__ == '__main__':
    hr = HttpRequester()
    # print(hr.send_request(method="get", url="")) #检查参数
    # print(hr.send_request(url="http://www.baidu.com")) #检查没有method时报错逻辑
