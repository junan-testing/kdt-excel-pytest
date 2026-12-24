# 贡献指南

感谢参与 kdt-excel-pytest。本文约定提交信息格式与分支管理方式，提交前请先阅读。

## 提交规范

采用 [Conventional Commits](https://www.conventionalcommits.org/zh-hans/) 格式：

```text
<type>(<scope>): <subject>
```

- `type`：必填，见下表
- `scope`：可选，表示影响范围，例如 `testcases`、`utils`、`config`、`mock`、`docs`
- `subject`：简短描述，使用中文、动宾结构、不超过 50 个字符，结尾不加句号
- 一次提交只做一件事；涉及多个不相关改动时拆分为多个提交
- 正文（可选）说明改动原因和影响范围，每行不超过 72 个字符

| type | 含义 |
| --- | --- |
| `feat` | 新增功能、断言、提取或关键字 |
| `fix` | 修复缺陷 |
| `docs` | 文档变更 |
| `refactor` | 重构（不改变外部行为） |
| `perf` | 性能优化 |
| `test` | 新增或调整用例 |
| `style` | 格式调整，不影响逻辑 |
| `build` | 依赖、打包或构建相关 |
| `ci` | CI 配置或脚本 |
| `chore` | 杂项，如清理产物、调整配置模板 |
| `revert` | 回滚提交 |

破坏性变更在 `type` 后加 `!`，并在正文中写明迁移方式，例如：

```text
feat(config)!: environment.ini 新增 [mock_url] 配置段

BREAKING CHANGE: 旧的 mock 地址配置不再读取。
```

提交示例：

```text
feat(utils): 新增正则提取器支持
fix(testcases): 修复用例执行顺序分组错误
docs: 重写 README 并补充配置说明
chore: 忽略 slow_api 与日志生成文件
```

## 分支管理

当前仓库为单分支 `master` 模式，约定如下：

- `master`：主分支，始终保持可运行
- `feature/<简述>`：新功能，例如 `feature/mock-service`
- `fix/<简述>`：缺陷修复，例如 `fix/assert-nested-field`
- `docs/<简述>`：文档调整，例如 `docs/readme-cleanup`
- 分支名使用小写字母、数字和短横线

工作流程：

1. 从最新 `master` 切出短生命周期分支
2. 在分支上完成改动并本地验证（至少能成功收集用例）
3. 提交前对照提交规范自查
4. 通过 Gitee Pull Request 合并到 `master`，描述改动内容与验证方式
5. 合并后删除已合并的临时分支

## 发布版本

- 使用语义化版本：`v主版本.次版本.修订号`
- 在 `master` 上打标签，例如 `git tag v1.0.0 && git push origin v1.0.0`

## 代码与文档约定

- Python 代码保持 4 空格缩进，命名清晰
- 禁止在代码或配置中提交真实数据库密码、Webhook、邮箱授权码、内网地址
- 本地凭据使用占位符或未跟踪的本地配置
- 修改 Excel 用例字段时同步更新 README 的字段说明
- 不提交 `report/`、`log/`、`slow_api/*.csv`、IDE 配置和缓存文件
- 仓库名称与分支使用小写字母和连字符
