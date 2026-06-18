# 新闻项目 Docker 运行说明

## 目录结构

```text
news-project/
├── backend/   # FastAPI 后端、Docker Compose、MySQL 初始化脚本
└── frontend/  # Vue/Vite 前端源码
```

## 运行前准备

请先安装并启动 Docker Desktop。第一次运行需要联网下载基础镜像和安装依赖。

## 启动项目

进入后端目录执行：

```bash
cd backend
docker compose up -d --build
```

启动成功后访问：

```text
前端页面：http://localhost:8080
后端接口：http://localhost:8000
MySQL：127.0.0.1:3307
```

## 常用命令

查看容器状态：

```bash
docker compose ps
```

查看日志：

```bash
docker compose logs -f
```

停止项目：

```bash
docker compose down
```

清空数据库并重新初始化：

```bash
docker compose down -v
docker compose up -d --build
```

## 说明

`backend/docker-compose.yml` 会同时启动三个服务：

- `db`：MySQL 数据库。
- `backend`：FastAPI 后端。
- `frontend`：Nginx 托管的 Vue 前端。

前端请求 `/api/...` 时，会由 Nginx 自动转发给后端容器；后端通过 Docker 内部服务名 `db` 连接 MySQL。
