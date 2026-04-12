FROM python:3.11-slim

# 设置清华镜像源
RUN sed -i 's|deb.debian.org|mirrors.tuna.tsinghua.edu.cn|g' /etc/apt/sources.list && \    sed -i 's|security.debian.org|mirrors.tuna.tsinghua.edu.cn|g' /etc/apt/sources.list

# 安装依赖
RUN apt-get update && apt-get install -y --no-install-recommends \    curl \    && rm -rf /var/lib/apt/lists/*

# 安装uv
RUN curl -sSf https://raw.githubusercontent.com/astral-sh/uv/main/install.sh | sh

# 设置工作目录
WORKDIR /app

# 复制依赖文件
COPY pyproject.toml .

# 安装依赖
RUN ~/.local/bin/uv sync

# 复制源代码
COPY src/ src/
COPY tests/ tests/

# 暴露端口
EXPOSE 8000

# 运行应用
CMD ["~/.local/bin/uv", "run", "python", "src/backend/app.py"]
