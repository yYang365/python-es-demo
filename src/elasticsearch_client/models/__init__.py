"""
数据模型和类型定义

此模块包含系统中使用的数据结构：
- 配置模型
- 响应模型
- 错误类型定义
"""

from .config_models import ElasticsearchConfig, HealthConfig, LoggingConfig, RetryConfig
from .error_models import ErrorCode, ESError
from .response_models import DocumentResult, IndexInfo, OperationResult

__all__ = [
    "ElasticsearchConfig",
    "RetryConfig",
    "LoggingConfig",
    "HealthConfig",
    "OperationResult",
    "IndexInfo",
    "DocumentResult",
    "ESError",
    "ErrorCode",
]
