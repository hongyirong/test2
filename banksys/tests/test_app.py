import pytest
from src.backend.app import health_check, load_data
from pathlib import Path


def test_health_check():
    """测试健康检查功能"""
    result = health_check()
    assert result == {"status": "healthy", "service": "banksys"}


def test_load_data():
    """测试数据加载功能"""
    data = load_data()
    assert isinstance(data, dict)
    
    # 检查数据目录是否存在
    data_path = Path("C:/workspace/other_data/test_cicd/banksys/data")
    if data_path.exists() and any(data_path.glob("*.csv")):
        # 如果有数据文件，检查是否成功加载
        assert len(data) > 0
    else:
        # 如果没有数据文件，返回空字典
        assert len(data) == 0


def test_data_path_exists():
    """测试数据路径是否存在"""
    data_path = Path("C:/workspace/other_data/test_cicd/banksys/data")
    # 数据路径应该存在
    assert data_path.exists()
    assert data_path.is_dir()