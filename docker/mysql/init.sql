SET NAMES utf8mb4;

CREATE TABLE IF NOT EXISTS news_category (
    id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    sort_order INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS news (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    description VARCHAR(500),
    content TEXT NOT NULL,
    image VARCHAR(255),
    author VARCHAR(50),
    category_id INT NOT NULL,
    views INT NOT NULL DEFAULT 0,
    publish_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX fk_news_category_idx (category_id),
    INDEX idx_publish_time (publish_time),
    CONSTRAINT fk_news_category FOREIGN KEY (category_id) REFERENCES news_category(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `user` (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    nickname VARCHAR(50),
    avatar VARCHAR(255) DEFAULT 'https://fastly.jsdelivr.net/npm/@vant/assets/cat.jpeg',
    gender ENUM('male', 'female', 'unknown') DEFAULT 'unknown',
    bio VARCHAR(500) DEFAULT '这个人很懒，什么都没留下',
    phone VARCHAR(20) UNIQUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX username_UNIQUE (username),
    INDEX phone_UNIQUE (phone)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS user_token (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    token VARCHAR(255) NOT NULL UNIQUE,
    expires_at DATETIME NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX token_UNIQUE (token),
    INDEX fk_user_token_user_idx (user_id),
    CONSTRAINT fk_user_token_user FOREIGN KEY (user_id) REFERENCES `user`(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS favorite (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    news_id INT NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY user_news_unique (user_id, news_id),
    INDEX fk_favorite_user_idx (user_id),
    INDEX fk_favorite_news_idx (news_id),
    CONSTRAINT fk_favorite_user FOREIGN KEY (user_id) REFERENCES `user`(id) ON DELETE CASCADE,
    CONSTRAINT fk_favorite_news FOREIGN KEY (news_id) REFERENCES news(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS history (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    news_id INT NOT NULL,
    view_time DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX fk_history_user_idx (user_id),
    INDEX fk_history_news_idx (news_id),
    INDEX idx_view_time (view_time),
    CONSTRAINT fk_history_user FOREIGN KEY (user_id) REFERENCES `user`(id) ON DELETE CASCADE,
    CONSTRAINT fk_history_news FOREIGN KEY (news_id) REFERENCES news(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO news_category (id, name, sort_order) VALUES
    (1, '推荐', 1),
    (2, '科技', 2),
    (3, '财经', 3),
    (4, '体育', 4)
ON DUPLICATE KEY UPDATE name = VALUES(name), sort_order = VALUES(sort_order);

INSERT INTO news (id, title, description, content, image, author, category_id, views, publish_time) VALUES
    (1, 'Docker 入门：把前后端和数据库放进同一套环境', '用容器统一开发环境，减少本机配置差异。', 'Docker 可以把应用运行所需的系统、依赖和启动命令打包成镜像。通过 docker compose，可以一次启动前端、后端和数据库。', 'https://picsum.photos/seed/docker-news/640/360', '系统作者', 1, 12, NOW()),
    (2, 'FastAPI 项目接入异步 MySQL', '使用 SQLAlchemy AsyncSession 与 aiomysql 访问数据库。', '在容器中访问数据库时，主机名应该使用 compose 服务名，例如 db，而不是 localhost。', 'https://picsum.photos/seed/fastapi-news/640/360', '后端组', 2, 8, NOW()),
    (3, 'Vue 前端通过 Nginx 代理访问后端接口', '前端请求 /api，由 Nginx 转发给后端服务。', '这种方式可以避免浏览器跨域问题，也让用户只需要访问一个前端端口。', 'https://picsum.photos/seed/vue-news/640/360', '前端组', 2, 5, NOW()),
    (4, '本地开发数据库与容器数据库如何区分', '容器 MySQL 映射到宿主机 3307，避免占用本机 3306。', '如果本机已有 MySQL，compose 中的端口映射可以改成其他端口。容器内部服务仍然使用 db:3306 通信。', 'https://picsum.photos/seed/mysql-news/640/360', '数据库组', 3, 3, NOW())
ON DUPLICATE KEY UPDATE title = VALUES(title);
