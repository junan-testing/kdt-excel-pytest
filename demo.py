#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/11/15 02:33
# @Author : LYH
# @File : demo.py
# @IDE : PyCharm
import jinja2


# data = {"name": "zhangsan"}
# t = jinja2.Template("my name is {{name}}")
# print(t.render(data))
#
# new=jinja2.Template("my name is {{name}}").render(data)
# print(new)

# import requests
#
# login_data = {
#     "method": "post",
#     "url": "http://192.168.11.131:8888/api/private/v1/login",
#     "data": {"username": "admin", "password": "123456"}
# }
#
# upload_data = {
#     "method": "post",
#     "url": "http://192.168.11.131:8888/api/private/v1/upload",
#     "headers": None,
#     "files": None
# }
#
# # 拿token
# res1 = requests.request(**login_data)
# token = res1.json()["data"]["token"]
# print(token)
#
# upload_data["headers"] = {"Authorization": token}
# # files 对应的值类似于 {参数名: 元组}
# # 参数名在1.9图片上传接口中应该是 file
# # 参数值元组(参数1, 参数2, 参数3)
# # 第1个参数, 上传服务器时用的文件名, 如果没传, 则默认用 open() 函数中打开的文件的文件名
# # 第2个参数, 用 open() 函数打开的文件对象
# # 第3个参数, 文件类型
#
# with open("./file/1.jpg", "rb") as file:
#     files = {
#         "file": (
#             "1.jpg", file,  # 使用filename作为上传时的文件名
#             "image/jpg"
#         )
#     }
#     # print(files)
#     upload_data["files"] = files
#     res2 = requests.request(**upload_data)
#     print(res2.json())
#
# files={file:("1.jpg",open("./file/1.jpg","rb"),"jpg")}
#
# resp=requests.get("http://www.baidu.com?wd=1")
# print(resp.cookies)

# import requests
#
# res = requests.get("http://192.168.10.164:5173/api/auth/captcha")
# print(res.status_code)
# print(res.elapsed.microseconds)  # 耗时,单位是微秒
# print(res.elapsed.seconds)  # 耗时秒数，不足1秒时，显示0
# print(res.elapsed.total_seconds())  # 统计耗时总秒数


# class User:
#     def __init__(self,name,age):
#         self.__name = name  # 当该属性为私有属性的时候，只能被类内部访问
#         self.__age = age
#
#     # 我们通过的两个方法进行属性访问
#     def __get_name(self):
#         return self.__name
#
#     def get_age(self):
#         return self.__age
#
#
#     def run(self):
#         print(f"{self.__get_name()} 正在奔跑")
#
# if __name__ == '__main__':
#     u1=User("zhangsan",18)
#     print(u1.get_age())
#     u1.run()


class Person(object):
    def __init__(self):
        self.name = "zhangsan"


class Student(Person):
    pass


if __name__ == '__main__':
    print(Student().name)
