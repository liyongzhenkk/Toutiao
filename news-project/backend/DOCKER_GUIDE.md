# Docker 本地运行指南

## 这套配置做了什么

本项目现在用 `docker-compose.yml` 同时启动三个容器：

- `db`：MySQL 8.0，保存新闻、用户、收藏、浏览历史等数据。
- `backend`：FastAPI 后端，运行 `uvicorn main:app`，对外暴露 `8000` 端口。
- `frontend`：Vue/Vite 前端，先构建静态文件，再用 Nginx 提供页面，对外暴露 `8080` 端口。

你平时只需要打开 `http://localhost:8080`。前端请求 `/api/...` 时，Nginx 会自动转发到后端容器。

## 为什么不能在 Docker 里继续用 localhost

在你的电脑上，`localhost` 指的是你的电脑本机。在 Docker 容器里，`localhost` 指的是“当前这个容器自己”。所以后端容器里如果写 `localhost:3306`，它找的是后端容器内部的 MySQL，而不是数据库容器。

Compose 会给每个服务一个内部域名。本项目中：

- 后端访问数据库用 `db:3306`
- 前端 Nginx 访问后端用 `backend:8000`
- 你的浏览器访问前端用 `localhost:8080`

## 第一次启动

在后端项目目录执行：

```bash
cd /Users/liyongzhen/Desktop/daily/Toutiao
docker compose up --build
```

第一次会比较慢，因为要下载 Python、Node、Nginx、MySQL 镜像并安装依赖。

启动完成后访问：

```text
前端页面：http://localhost:8080
后端接口：http://localhost:8000
MySQL：127.0.0.1:3307
```

## 常用命令

后台启动：

```bash
docker compose up -d --build
```

查看日志：

```bash
docker compose logs -f
```

只看后端日志：

```bash
docker compose logs -f backend
```

停止容器：

```bash
docker compose down
```

停止并删除数据库数据，重新执行初始化 SQL：

```bash
docker compose down -v
docker compose up --build
```

## 文件说明

- `Dockerfile`：后端镜像构建文件，安装 Python 依赖并启动 FastAPI。
- `requirements.txt`：后端 Python 依赖列表。
- `docker-compose.yml`：统一编排前端、后端、数据库。
- `docker/frontend.Dockerfile`：前端镜像构建文件，负责 `npm ci`、`npm run build` 和 Nginx 部署。
- `docker/frontend.Dockerfile` 内的 Nginx 配置：负责页面刷新回退和 `/api` 代理。
- `docker/mysql/init.sql`：MySQL 第一次创建数据卷时执行，建表并插入演示新闻。
- `/Users/liyongzhen/Desktop/daily/HeimaJuejin/xwzx-news/.dockerignore`：忽略前端 `node_modules/` 和 `dist/`，避免 Docker 构建上下文过大。

## 小白理解版

镜像可以理解为“安装包”，容器可以理解为“运行中的软件”。`Dockerfile` 负责制作镜像，`docker compose` 负责把多个容器按顺序启动起来。

本项目的流程是：MySQL 先启动并建表，后端再连接 MySQL，前端最后启动并把接口请求代理给后端。这样你不用分别配置 Node、Python、MySQL 运行环境，只要 Docker 能跑，这套项目就能按同样方式启动。

## 注意事项

`docker-compose.yml` 中前端路径写的是你的本机绝对路径：

```text
/Users/liyongzhen/Desktop/daily/HeimaJuejin/xwzx-news
```

如果前端目录移动了，需要同步修改 `frontend.build.context`。另外，前端源码里有第三方 AI 接口 Key，生产环境不要把真实密钥放在浏览器端代码里。
