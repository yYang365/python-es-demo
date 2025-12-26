"""
错误数据模型

定义错误处理相关的数据结构。
"""

from dataclasses import dataclass
from enum import Enum
from typing import Any, Dict, Optional


class ErrorCode(Enum):
    """错误代码枚举"""

    # 连接错误 (1000-1099)
    ES_CONNECTION_FAILED = 1001
    ES_CONNECTION_TIMEOUT = 1002
    ES_CONNECTION_LOST = 1003
    ES_AUTH_FAILED = 1004

    # 索引错误 (1100-1199)
    INDEX_NOT_FOUND = 1101
    INDEX_ALREADY_EXISTS = 1102
    MAPPING_INCOMPATIBLE = 1103
    INDEX_DELETE_DENIED = 1104

    # 文档错误 (1200-1299)
    DOCUMENT_NOT_FOUND = 1201
    DOCUMENT_INVALID = 1202
    VERSION_CONFLICT = 1203
    BULK_OPERATION_FAILED = 1204

    # 查询错误 (1300-1399)
    QUERY_SYNTAX_ERROR = 1301
    QUERY_TIMEOUT = 1302
    AGGREGATION_FAILED = 1303

    # 配置错误 (1400-1499)
    CONFIG_INVALID = 1401
    CONFIG_MISSING = 1402
    CONFIG_CONFLICT = 1403

    # 系统错误 (1500-1599)
    RESOURCE_EXHAUSTED = 1501
    INTERNAL_ERROR = 1502
    SERVICE_UNAVAILABLE = 1503


@dataclass
class ESError(Exception):
    """Elasticsearch客户端错误"""

    code: ErrorCode
    message: str
    context: Optional[Dict[str, Any]] = None
    cause: Optional[Exception] = None

    def __str__(self) -> str:
        return f"[{self.code.name}] {self.message}"
