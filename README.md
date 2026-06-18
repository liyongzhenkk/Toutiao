# 头条新闻 (Toutiao News)

基于 FastAPI + Vue 的全栈新闻资讯平台，支持新闻浏览、用户认证、收藏和历史记录等功能。

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端框架 | FastAPI 0.115 |
| ORM | SQLAlchemy 2.0 (异步) |
| 数据库 | MySQL 8.0 |
| 认证 | Token + bcrypt |
| 前端 | Vue 3 + Vite + Nginx |
| 部署 | Docker Compose |

## 项目结构

```
Toutiao/
├── main.py                 # 应用入口
├── config/
│   └── db_conf.py          # 数据库连接配置
├── crud/                   # 数据库操作层
│   ├── news.py
│   ├── user.py
│   ├── favorite.py
│   └── history.py
├── models/                 # SQLAlchemy ORM 模型
│   ├── news.py
│   ├── users.py
│   ├── favorite.py
│   └── history.py
├── routers/                # API 路由
│   ├── news.py             # /api/news/*
│   ├── users.py            # /api/user/*
│   ├── favorite.py         # /api/favorite/*
│   └── history.py          # /api/history/*
├── schemas/                # Pydantic 请求/响应模型
│   ├── news.py
│   ├── users.py
│   ├── favorite.py
│   └── history.py
├── utils/                  # 工具函数
│   ├── auth.py             # Token 认证
│   ├── response.py         # 统一响应格式
│   ├── exception.py        # 自定义异常
│   └── exception_handlers.py
├── docker/
│   ├── mysql/init.sql      # 数据库初始化 SQL
│   └── frontend.Dockerfile # 前端构建文件
├── docker-compose.yml      # 容器编排
├── Dockerfile              # 后端镜像
└── requirements.txt        # Python 依赖
```

## API 接口

### News 新闻 (`/api/news`)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/categories` | 获取新闻分类列表 |
| GET | `/list?categoryId=&page=&pageSize=` | 分页获取新闻列表 |
| GET | `/detail?id=` | 获取新闻详情（含浏览量+1） |

### User 用户 (`/api/user`)

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/register` | 用户注册 |
| POST | `/login` | 用户登录 |
| GET | `/info` | 获取当前用户信息（需 Token） |
| PUT | `/update` | 更新用户信息（需 Token） |
| PUT | `/password` | 修改密码（需 Token） |

### Favorite 收藏 (`/api/favorite`)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/list` | 获取收藏列表（需 Token） |
| POST | `/add` | 添加收藏 |
| DELETE | `/remove?newsId=` | 取消收藏 |
| DELETE | `/clear` | 清空收藏 |

### History 历史 (`/api/history`)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/list` | 获取浏览历史（需 Token） |
| POST | `/add` | 添加浏览记录 |
| DELETE | `/remove?newsId=` | 删除单条历史 |
| DELETE | `/delete/{news_id}` | 删除单条历史（路径参数） |
| DELETE | `/clear` | 清空历史 |

## 快速开始（Docker）

确保已安装 Docker Desktop，然后执行：

```bash
docker compose up -d --build
```

启动后访问：

| 服务 | 地址 |
|------|------|
| 前端页面 | http://localhost:8080 |
| 后端接口 | http://localhost:8000 |
| MySQL | 127.0.0.1:3307 |

### 常用命令

```bash
docker compose logs -f          # 查看日志
docker compose logs -f backend  # 仅看后端日志
docker compose down             # 停止容器
docker compose down -v          # 停止并清空数据库数据
```

## 本地开发

```bash
# 创建并激活虚拟环境
python -m venv .venv
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 确保本地 MySQL 已启动，数据库 news_app 已创建

# 启动开发服务器
python -m uvicorn main:app --reload
```

访问 http://127.0.0.1:8000/ 即可调试接口，交互式 API 文档在 http://127.0.0.1:8000/docs。

## 统一响应格式

```json
{
  "code": 200,
  "message": "success",
  "data": { ... }
}
```

## 注意事项

- 数据库密码通过环境变量 `ASYNC_DATABASE_URL` 配置，默认值仅用于本地开发，部署到生产环境前请替换为安全的凭据。
- CORS 当前允许所有来源（`*`），生产环境应限制具体域名。
- `docker-compose.yml` 中前端构建路径为绝对路径，如需使用 Docker 部署请修改 `frontend.build.context` 指向你的前端项目目录。
- 前端源码中的第三方 API Key 不应暴露在生产环境的浏览器端代码中。

## 许可

MIT License
