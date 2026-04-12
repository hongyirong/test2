# 消消乐游戏

## 项目简介

消消乐网页版是一个基于Flask和JavaScript开发的交互式三消游戏，具有以下特点：

- 交互式游戏界面
- 实时消除动画
- 连锁特效
- 计分系统
- 步数统计

## 技术栈

- 后端：Flask
- 前端：HTML, CSS, JavaScript
- 部署：Docker
- CI/CD：GitHub Actions

## 项目结构

```
match-three-game/
├── .github/workflows/ci.yml       # GitHub Actions CI/CD配置
├── src/
│   ├── backend/app.py              # 后端Flask应用
│   ├── core/                       # 核心业务逻辑
│   ├── utils/                      # 工具函数
│   └── static/                     # 静态文件
│       ├── index.html              # 前端页面
│       ├── style.css               # 样式文件
│       └── game.js                 # 游戏逻辑
├── tests/                          # 测试文件
├── Dockerfile                      # Docker构建文件
├── .dockerignore                   # Docker忽略文件
├── .gitignore                      # Git忽略文件
├── .gitattributes                  # Git属性配置
├── pyproject.toml                  # Python项目配置
└── README.md                       # 项目说明
```

## 安装与运行

### 本地运行

1. 克隆项目

```bash
git clone https://github.com/hongyirong/test2.git
cd match-three-game
```

2. 安装依赖

```bash
pip install -e .
```

3. 运行应用

```bash
python src/backend/app.py
```

4. 访问游戏

打开浏览器，访问 `http://localhost:8000`

### Docker运行

1. 构建Docker镜像

```bash
docker build -t match-three-game .
```

2. 运行容器

```bash
docker run -d --name match-three-game -p 8000:8000 match-three-game
```

3. 访问游戏

打开浏览器，访问 `http://localhost:8000`

## 游戏玩法

1. 点击两个相邻的方块进行交换
2. 当有3个或以上相同颜色的方块连成一线时，它们会被消除
3. 消除方块后，上方的方块会下落，顶部会生成新的方块
4. 每次消除方块会获得分数
5. 游戏会记录你的步数

## 部署

项目配置了GitHub Actions CI/CD流程，当代码推送到main分支时，会自动：

1. 运行测试
2. 构建Docker镜像并推送到GitHub Container Registry
3. 部署到配置的服务器

## 配置

需要在GitHub仓库中设置以下Secrets：

- `SSH_HOST`：服务器IP地址
- `SSH_USER`：服务器登录用户名
- `SSH_PORT`：SSH端口
- `SSH_PRIVATE_KEY`：SSH私钥
- `GH_PAT`：GitHub Personal Access Token

## 测试

运行测试：

```bash
pytest
```

查看测试覆盖率：

```bash
pytest --cov=src
```
