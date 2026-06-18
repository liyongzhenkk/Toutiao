# 仓库指南

## 项目结构与模块组织

本仓库当前是一个 FastAPI 后端项目，入口文件为 `main.py`。接口按业务拆分在 `routers/` 中，目前包括 `news.py`、`users.py`、`favorite.py` 和 `history.py`。数据库访问逻辑放在 `crud/`，SQLAlchemy 模型放在 `models/`，Pydantic 请求和响应结构放在 `schemas/`。数据库连接配置位于 `config/db_conf.py`，认证、响应封装和异常处理等通用逻辑位于 `utils/`。

`test_main.http.py` 目前为空，可作为后续接口测试或请求示例的起点。`.venv/`、`__pycache__/`、`.DS_Store` 和 `.idea/` 属于本地环境或编辑器生成内容，不应作为业务代码修改重点。

## 构建、测试与本地开发命令

- `source .venv/bin/activate`：启用项目本地 Python 虚拟环境。
- `python -m uvicorn main:app --reload`：启动 FastAPI 开发服务，默认访问 `http://127.0.0.1:8000/`。
- `python -m pytest`：运行 Python 测试；当前测试文件较少，新增测试后使用该命令验证。
- `python -m pip install fastapi uvicorn sqlalchemy aiomysql pydantic`：缺少依赖时安装核心运行包。

项目依赖 MySQL，默认连接 `news_app` 数据库。运行服务前请确认本机 MySQL 已启动，并且 `config/db_conf.py` 中的连接地址、账号和密码可用。

## 编码风格与命名约定

Python 代码使用 4 空格缩进。文件、函数和变量使用 `snake_case`，类名使用 `PascalCase`。新增功能时保持现有分层：路由只处理 HTTP 入参和返回，业务查询和写入放入 `crud/`，数据表结构放入 `models/`，接口数据结构放入 `schemas/`。

新增业务模块时，建议在 `routers/`、`crud/`、`models/`、`schemas/` 中使用相同业务名，例如 `comment.py` 或 `category.py`，便于定位和维护。

## 测试指南

建议新增测试文件命名为 `test_*.py`。接口测试可使用 FastAPI `TestClient`；涉及异步数据库逻辑时，应使用测试数据库或 mock 数据库会话，避免直接污染本地开发数据。新增或修改接口时，至少覆盖成功响应、参数错误和数据库异常路径。

## 提交与 Pull Request 规范

当前目录没有 Git 历史，无法推断既有提交规范。建议使用简洁、明确的祈使句提交信息，例如 `Add news favorite endpoint`、`Fix user login validation`。

Pull Request 应说明改动目的、影响的模块、数据库或配置变化，以及已执行的测试命令。接口响应格式变化、认证逻辑变化或数据库字段变化需要在描述中明确标出。

## 安全与配置提示

`config/db_conf.py` 当前包含本地数据库账号密码。不要提交生产环境密钥；后续建议改为从环境变量读取数据库 URL。当前 CORS 允许所有来源，仅适合本地开发，部署前应限制允许的域名。
