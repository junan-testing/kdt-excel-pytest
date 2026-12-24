# kdt-excel-pytest

基于 **Excel + Pytest** 的关键字驱动（KDT）接口自动化测试框架。测试用例在 Excel 中按行定义，由 pytest 参数化执行，覆盖 HTTP 请求、响应断言、数据库断言、数据提取、Mock 服务、测试数据清理与消息通知等场景。

## 功能特性

- **Excel 用例管理**：第 1 行为中文表头，第 2 行为字段名，第 3 行起为用例
- **HTTP 请求**：支持常见请求方法、请求头、URL/表单/JSON/文件参数
- **断言**：支持状态码、响应字段、JSONPath 断言及数据库断言（`pytest-assume` 多字段断言）
- **数据提取**：JSON 提取、SQL 提取、正则提取，提取结果可在后续用例中通过模板引用
- **环境管理**：`test` / `sting` / `prod` 多环境配置与运行参数切换
- **测试数据清理**：会话结束后自动执行清理 SQL
- **Mock 服务**：内置 Flask Mock 服务，用例可通过 `is_mock` 切换至 Mock 地址
- **报告与通知**：Allure 报告，支持钉钉、企业微信、邮件通知
- **慢接口统计**：记录慢接口请求到 `slow_api/` 下的 CSV
- **其他**：用例重试、执行顺序分组、验证码识别（ddddocr）、Redis / RabbitMQ 示例

## 环境要求

- Python 3.10
- MySQL（数据库断言与数据清理）
- Allure 命令行工具（生成/查看报告）
- 可选：Redis、RabbitMQ（仅 demo 与部分扩展功能使用）

## 快速开始

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 安装 Allure 命令行（任选其一）
npm install -g allure-commandline
# 或从 https://github.com/allure-framework/allure2/releases 下载并加入 PATH

# 3. 编辑 config/environment.ini：配置各环境 BASE_URL 与数据库连接
#    编辑 config/message.ini：配置钉钉/企业微信/邮件通知（不需要通知可留占位值）

# 4. 执行测试（环境参数：test / sting / prod，默认 test）
python run.py test

# 5. 查看报告
#    report/html_report/index.html
```

也可以直接调用 pytest：

```bash
python -m pytest testcases/test_runner.py --env=test -v
```

### 启动 Mock 服务

```bash
python run_mock_server.py
# 默认监听 http://127.0.0.1:5000，地址对应 environment.ini 的 [mock_url]
```

在 Excel 中将用例的 `is_mock` 置为 1，即可把请求发送到 Mock 地址。

## 项目结构

```text
kdt-excel-pytest/
├── apiException/
│   └── custom_exception.py        # 自定义异常
├── config/
│   ├── config.py                  # 全局配置入口
│   ├── environment.ini            # 多环境 URL 与数据库配置（占位符）
│   ├── message.ini                # 通知与报告链接配置（占位符）
│   └── path_manage.py             # 路径管理
├── data/
│   ├── 测试用例.xlsx               # 精简用例
│   └── 测试用例完整版.xlsx         # 默认执行的完整用例
├── demo/                          # RabbitMQ 等示例
├── file/                          # 文件上传用例使用的测试文件
├── log/                           # 运行日志（运行时生成，不入库）
├── mock_server/
│   ├── app.py                     # Flask Mock 服务
│   └── mock_data.json             # Mock 数据
├── report/                        # Allure 结果与 HTML 报告（运行时生成，不入库）
├── slow_api/                      # 慢接口统计 CSV（运行时生成，不入库）
├── testcases/
│   └── test_runner.py             # pytest 参数化执行入口
├── utils/                         # 请求、断言、提取、数据库、通知等工具
├── conftest.py                    # pytest 钩子与环境变量注入
├── demo.py                        # 示例代码
├── pytest.ini                     # 日志与 pytest 配置
├── requirements.txt               # Python 依赖
├── run.py                         # 执行入口
└── run_mock_server.py             # Mock 服务入口
```

## Excel 用例编写说明

默认读取 `data/测试用例完整版.xlsx` 的 `Sheet1`，第 2 行为字段名，第 3 行起为数据。

| 字段 | 说明 |
| --- | --- |
| `id` / `feature` / `story` / `order` / `title` | 用例标识、模块、场景、执行顺序、标题 |
| `method` / `path` | 请求方法与接口路径 |
| `headers` / `params` / `data` / `json` / `files` | 请求头、URL 参数、表单、JSON 体、上传文件 |
| `check` / `expected` | 响应校验字段与预期结果（写法见「断言模版」Sheet） |
| `sql_check` / `sql_expected` | 数据库校验字段与预期结果 |
| `jsonExData` / `sqlExData` / `reExData` | JSON、SQL、正则提取配置 |
| `reruns` | 重试次数 |
| `is_mock` | 是否走 Mock 地址：1 是，0 否 |
| `is_true` | 是否执行：1 是，0 否 |

提取出的变量可在后续用例中使用 Jinja2 模板语法引用，例如 `{{ token }}`。

> `config/config.py` 中的 `SQL1` / `SQL2` 定义了会话结束后的清理语句，编写用例时请确保清理条件不会误删非测试数据。

## 配置说明

### config/environment.ini

- `[test_base_url]`、`[sting_base_url]`、`[prod_base_url]`、`[mock_url]`：各环境 `BASE_URL`
- `[test_database]`、`[sting_database]`、`[prod_database]`：`HOST`、`PORT`、`DATABASE`、`USER`、`PASSWORD`、`CHARSET`

仓库中全部为占位符，请在本地填写真实值；建议直接使用本地独立配置文件并避免提交。

### config/message.ini

- `[dingding]`：钉钉机器人 `webhook` 与 `secret`
- `[wechat]`：企业微信机器人 `webhook`
- `[email]`：发件账号、授权码、收件人
- `[report]`：各环境测试报告链接

不需要通知时保留占位值即可。

## 测试报告与日志

- Allure JSON 结果：`report/json_report/`
- HTML 报告：`report/html_report/index.html`
- 运行日志：`log/test.log`
- 慢接口 CSV：`slow_api/<时间戳>api_request.csv`

## 注意事项

1. 先用 `test` 环境验证，再考虑 `prod`
2. 会话结束会清理测试数据，执行前确认 `SQL1` / `SQL2` 影响范围
3. Mock 服务默认以 debug 模式启动，仅用于本地调试
4. 仓库内配置均为占位符，请勿提交真实的数据库密码、Webhook、邮箱授权码
5. 验证码识别依赖 ddddocr，首次运行可自动下载模型或按需手动放置模型文件

## 开发规范

- **提交规范**：采用 Conventional Commits，格式 `<type>(<scope>): <描述>`，详见 [CONTRIBUTING.md](CONTRIBUTING.md)
- **分支管理**：`master` 为主分支；功能、修复、文档使用 `feature/*`、`fix/*`、`docs/*` 短生命周期分支，通过 Pull Request 合并
- **发布**：使用语义化版本标签 `vX.Y.Z`
- **仓库命名**：小写字母 + 连字符，例如本仓库 `kdt-excel-pytest`

## 仓库地址

- Gitee: <https://gitee.com/lyh53/kdt-excel-pytest>
