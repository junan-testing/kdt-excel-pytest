## KDTExcelPytest

基于Excel和Pytest的关键词驱动测试框架，用于自动化API测试。



### 项目简介

本项目是一个基于Excel的关键词驱动测试(KDT)框架，使用Pytest作为测试执行引擎。该框架允许用户在Excel表格中定义测试用例，并自动执行这些测试用例，支持HTTP请求、断言、数据提取和数据库操作等功能。
项目结构



### 项目结构

```
KDTExcelPytest/
├── config/              # 配置文件目录
│   └── config.py        # 全局配置文件
├── data/                # 测试数据目录
│   ├── 测试用例.xlsx      # 测试用例文件
│   └── 测试用例完整版.xlsx # 完整测试用例文件
├── file/                # 测试文件目录
│   └── 1.jpg            # 测试用图片文件
├── log/                 # 日志文件目录
│   └── test.log         # 测试日志文件
├── report/              # 测试报告目录
│   └── html_report/     # HTML测试报告
├── conftest.py          # Pytest配置文件
├── pytest.ini           # Pytest配置文件
└── demo.py              # 示例代码文件

```



### 环境配置

- Python 3.10
- 测试环境URL: `http://192.168.11.131:8888/api/private/v1`
- MySQL数据库配置:
  - 主机: `192.168.11.131`
  - 端口: `3306`
  - 数据库名: `mydb`
  - 用户名: `root`
  - 密码: `123456`



### 主要功能

1. Excel测试用例管理: 使用Excel文件定义和管理测试用例
2. HTTP请求支持: 支持各种HTTP方法(get, post, put等)
3. 参数化测试: 支持从Excel中读取测试数据进行参数化测试
4. 断言机制: 支持HTTP响应断言和数据库断言
5. 数据提取: 支持从响应中提取数据供后续接口使用
6. 文件上传: 支持文件上传接口测试
7. 数据库清理: 测试完成后自动清理测试数据



### 使用说明

在 `/data/测试用例.xlsx` 中编写测试用例

配置 `/config/config.py` 中的环境参数

运行自动化测试: `run.py`

查看测试报告：`/report/html_report/index.html`

查看日志：`/log/test.log`

### 日志配置

日志文件: ./log/test.log

日志级别: info

控制台输出: 同时在控制台和文件中输出日志

注意事项：


- 项目使用PyCharm作为开发环境

- 测试完成后会自动清理数据库中的测试数据

- 框架支持token认证和文件上传等复杂场景测试
