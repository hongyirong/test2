# 银行数据分析系统

## 项目简介

银行数据分析系统是一个基于Streamlit的Web应用，用于分析银行相关数据。系统提供数据概览、数据分析和健康检查等功能。

## 项目结构

```
banksys/
├── .github/workflows/ci.yml
├── src/
│   ├── backend/app.py
│   ├── core/
│   └── utils/
├── tests/
├── Dockerfile
├── .dockerignore
├── .gitignore
├── .gitattributes
├── pyproject.toml
└── README.md
```

## 环境要求

- Python 3.11+
- Conda (推荐)

## 安装与运行

### 使用Conda

1. 创建虚拟环境
   ```bash
   conda create -n banksysenv python=3.11 -y
   conda activate banksysenv
   ```

2. 安装依赖
   ```bash
   cd banksys
   pip install -e .
   ```

3. 运行应用
   ```bash
   streamlit run src/backend/app.py --server.port=10010 --server.address=0.0.0.0
   ```

### 使用Docker

1. 构建镜像
   ```bash
   docker build -t banksys .
   ```

2. 运行容器
   ```bash
   docker run -p 10010:10010 banksys
   ```

## 访问地址

应用运行后，可以通过以下地址访问：
- 本地：http://localhost:10010
- 健康检查：http://localhost:10010/health

## 功能说明

1. **首页**：系统介绍和可用数据概览
2. **数据概览**：查看数据基本信息、数据类型和缺失值情况
3. **数据分析**：包括分布分析、相关性分析和趋势分析
4. **健康检查**：检查系统状态

## 数据目录

数据文件应放置在以下目录：
```
C:/workspace/other_data/test_cicd/banksys/data
```

支持CSV格式的数据文件。

## 测试

运行测试：
```bash
pytest --cov=src tests/
```

## CI/CD

项目配置了GitHub Actions CI，会在push到main分支或Pull Request时自动运行测试。

## 开发规范

参考开发规范：`C:\workspace\other_data\test_cicd\banksys\standards`