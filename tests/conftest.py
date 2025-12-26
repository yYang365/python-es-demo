"""
pytest配置文件

提供测试夹具和通用测试配置
"""

import asyncio
import os
from typing import Any, Dict

import pytest

# 设置测试环境变量
os.environ.setdefault("ES_HOST", "localhost:9200")
os.environ.setdefault("ES_TEST_INDEX_PREFIX", "test_")


@pytest.fixture(scope="session")
def event_loop():
    """创建事件循环用于异步测试"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def test_config() -> Dict[str, Any]:
    """提供测试配置"""
    return {
        "elasticsearch": {
            "hosts": ["http://localhost:9200"],
            "timeout": 30,
            "max_retries": 3,
        },
        "logging": {"level": "DEBUG", "format": "json"},
        "health": {"check_interval": 10},
    }


@pytest.fixture
def test_index_name() -> str:
    """生成测试索引名称"""
    import uuid

    return f"test_{uuid.uuid4().hex[:8]}"


@pytest.fixture
def sample_document() -> Dict[str, Any]:
    """提供示例文档"""
    return {
        "title": "测试文档",
        "content": "这是一个测试文档的内容",
        "author": "测试用户",
        "timestamp": "2024-01-01T12:00:00",
    }
