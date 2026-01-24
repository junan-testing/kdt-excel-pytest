#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2026/1/10 10:10
# @Author : LYH
# @File : data_preprocessor.py
# @IDE : PyCharm

"""
    图片验证码数据预处理
    ddddocr.DdddOcr().classification() 支持 PNG，也直接支持 JPEG、BMP 等常见格式的 bytes 或 PIL.Image 对象
"""

import os
import ddddocr  # OCR识别需要用到的库
import requests
from PIL import Image  # 这个库用于读取图片
import base64
from io import BytesIO  # 字节流
from utils.get_keywords import GetKeywords


# 因为登录失败是因为验证码的问题导致的，所以单独对登录失败进行失败重试是达不到效果的
# 所以需要在登录时同时调用获取验证码接口，因此考虑直接将验证码获取接口封装在数据预处理工具中
def get_auth_captcha():
    payload = {
        "method": "get",
        "url": os.environ["URL"] + "/api/auth/captcha",
    }
    response = requests.request(**payload).json()
    sn = GetKeywords.get_keyword(response, "sn")
    image = GetKeywords.get_keyword(response, "image")
    return sn, image


def dddd_ocr_text():
    """
    进行OCR识别的函数
    :return: 识别后的文本
    """
    sn, data = get_auth_captcha()
    # 分割data文本，得到头部信息和Base64编码部分
    encode_data = data.split(",")[1]

    # 解码Base64 元数据
    decode_data = base64.b64decode(encode_data)

    # 把解码数据调整为图像数据
    image = Image.open(BytesIO(decode_data))

    # 初始化
    ocr = ddddocr.DdddOcr()
    text = ocr.classification(image)
    return sn, text


sn_text = {}  # 用于存下全局的验证码和sn

run_nums = 0  # 用于表示次数来控制失败重试的时候会执行代码


def get_res_sn_text():
    """
    调用识别来获取sn和验证码
    通过去全局变量sn_text的控制来实现只去调用一次dddd_ocr_text
    """
    # 判断全局变量为空的时候才会去调用dddd_ocr_text函数
    global run_nums
    # 调用两次get_res_sn_text()后，分别处理完验证码和sn后才会刷新获取验证码和sn
    # 因为请求数据data中会调用两次，如下main中所示
    if not sn_text or run_nums % 2 == 0:
        sn, text = dddd_ocr_text()
        sn_text["sn"] = sn
        sn_text["text"] = text

    # 每次执行 +1
    run_nums += 1

    return sn_text


if __name__ == '__main__':
    os.environ["URL"] = "http://192.168.10.164:5173"
    # print(dddd_ocr_text())

    data = {"password": "admin", "username": "1000@admin", "sn": get_res_sn_text()["sn"],
            "captcha": get_res_sn_text()["text"]}
    # 调用两次get_res_sn_text()后，分别处理完验证码和sn后才会刷新获取验证码和sn
    print(data)
