# kdt-excel-pytest

Excel 写用例、pytest 执行的关键字驱动接口自动化框架。用例一行一条，请求、断言、提参、清理都在表格里配，不用为每个接口写 Python 代码。

## 能做什么

- Excel 管理用例：第 1 行中文表头，第 2 行字段名，第 3 行起是用例；默认读 `data/测试用例完整版.xlsx` 的 `Sheet1`，另有一份精简版 `data/测试用例.xlsx`
- HTTP 请求：常见方法、请求头、URL 参数 / 表单 / JSON / 文件上传
- 断言：状态码、响应字段、JSONPath、数据库断言，多字段断言用 `pytest-assume`，一条失败不挡后面的
- 数据提取：JSON / SQL / 正则三种，提取值用 Jinja2 模板在后续用例里引用，如 `{{ token }}`
- 多环境：`test` / `sting` / `prod` 三套地址和数据库配置，运行时传参切换
- Mock：内置 Flask Mock 服务（`mock_server/`），用例 `is_mock` 置 1 就打到 Mock 地址
- 报告与通知：Allure 报告；钉钉、企业微信、邮件通知
- 其他：用例重试（`reruns`）、按 `order` 分组排序、慢接口记录到 `slow_api/` 的 CSV、验证码识别（ddddocr）、会话结束自动执行清理 SQL
- `demo/` 和 `demo.py` 里有 Redis、RabbitMQ 的示例代码，只是示例，不是框架主流程

## 快速开始

环境：Python 3.10、MySQL（数据库断言和清理要用）、Allure 命令行工具。Redis、RabbitMQ 只在 demo 里用，不装不影响主流程。

```bash
pip install -r requirements.txt
npm install -g allure-commandline   # 或从 allure2 releases 下载后加到 PATH
```

改配置（仓库里全是占位符）：

- `config/environment.ini`：各环境 `BASE_URL` 和数据库连接
- `config/message.ini`：钉钉 / 企业微信 / 邮件通知，不需要就留占位值

执行：

```bash
python run.py test        # 环境参数 test / sting / prod，默认 test
# 或直接跑 pytest
python -m pytest testcases/test_runner.py --env=test -v
```

报告在 `report/html_report/index.html`，日志在 `log/test.log`。

启动 Mock 服务：

```bash
python run_mock_server.py   # 默认 http://127.0.0.1:5000，对应 environment.ini 的 [mock_url]
```

## Excel 字段速查

| 字段 | 说明 |
| --- | --- |
| `id` / `feature` / `story` / `order` / `title` | 用例标识、模块、场景、执行顺序、标题 |
| `method` / `path` | 请求方法与接口路径 |
| `headers` / `params` / `data` / `json` / `files` | 请求头、URL 参数、表单、JSON 体、上传文件 |
| `check` / `expected` | 响应校验字段与预期，写法见用例表「断言模版」Sheet |
| `sql_check` / `sql_expected` | 数据库校验字段与预期 |
| `jsonExData` / `sqlExData` / `reExData` | JSON、SQL、正则提取配置 |
| `reruns` / `is_mock` / `is_true` | 重试次数 / 是否走 Mock / 是否执行（1 是 0 否） |

## 目录

```text
config/       环境、通知配置与路径管理
data/         Excel 用例（精简版 + 完整版）
mock_server/  Flask Mock 服务和 mock_data.json
testcases/    test_runner.py，pytest 参数化执行入口
utils/        请求、断言、提取、数据库、通知、慢接口统计等工具
conftest.py   pytest 钩子与环境注入
run.py        执行入口（跑用例 → 生成报告 → 发通知）
```

`log/`、`report/`、`slow_api/` 是运行时生成的，不入库。

## 已知限制

- 仓库里的地址、数据库、Webhook、邮箱授权码都是占位符，不改配置直接跑会连不上，这是预期行为
- 会话结束会自动执行 `config/config.py` 里 `SQL1` / `SQL2` 的清理语句，跑之前先确认清理范围，别误删非测试数据；先在 `test` 环境验证，再碰 `prod`
- Mock 服务默认 debug 模式启动，只适合本地调试
- 验证码识别依赖 ddddocr，首次运行要下载模型
- Excel 列结构是写死的，增删列、改字段名都会让解析对不上
- 环境名 `sting` 是历史拼写（不是 `staging`），配置和传参都要照这个写

## 许可证

仓库暂未添加 LICENSE 文件。在补上之前，默认保留所有权利；想复用代码先开 Issue 问一下。

Gitee 镜像：<https://gitee.com/junan-testing/kdt-excel-pytest>
