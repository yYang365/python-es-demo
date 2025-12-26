"""
测试项目结构的基本验证
"""

import sys
from pathlib import Path

import pytest

# 添加src目录到Python路径
project_root = Path(__file__).parent.parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))


def test_package_import():
    """测试主包是否可以正确导入"""
    try:
        import elasticsearch_client

        assert elasticsearch_client.__version__ == "0.1.0"
    except ImportError as e:
        pytest.fail(f"无法导入elasticsearch_client包: {e}")


def test_core_modules_exist():
    """测试核心模块是否存在"""
    core_modules = [
        "elasticsearch_client.core",
        "elasticsearch_client.managers",
        "elasticsearch_client.models",
        "elasticsearch_client.utils",
    ]

    for module_name in core_modules:
        try:
            __import__(module_name)
        except ImportError as e:
            pytest.fail(f"无法导入核心模块 {module_name}: {e}")


def test_config_files_exist():
    """测试配置文件是否存在"""
    config_files = [
        "config/default.yaml",
        "config/development.yaml",
        "config/production.yaml",
    ]

    for config_file in config_files:
        config_path = project_root / config_file
        assert config_path.exists(), f"配置文件 {config_file} 不存在"


def test_project_structure():
    """测试项目目录结构是否正确"""
    required_dirs = [
        "src/elasticsearch_client",
        "src/elasticsearch_client/core",
        "src/elasticsearch_client/managers",
        "src/elasticsearch_client/models",
        "src/elasticsearch_client/utils",
        "tests/unit",
        "tests/property",
        "tests/integration",
        "config",
        "docs",
    ]

    for dir_path in required_dirs:
        full_path = project_root / dir_path
        assert (
            full_path.exists() and full_path.is_dir()
        ), f"目录 {dir_path} 不存在或不是目录"


def test_essential_files_exist():
    """测试必要文件是否存在"""
    essential_files = [
        "pyproject.toml",
        "README.md",
        "LICENSE",
        "Makefile",
        ".gitignore",
        ".env.example",
        "docker-compose.yml",
    ]

    for file_path in essential_files:
        full_path = project_root / file_path
        assert (
            full_path.exists() and full_path.is_file()
        ), f"文件 {file_path} 不存在或不是文件"
