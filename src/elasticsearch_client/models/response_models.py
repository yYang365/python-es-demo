"""
响应数据模型

定义API响应相关的数据结构。
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Any, Dict, List, Optional


@dataclass
class OperationResult:
    """操作结果模型"""

    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None
    error_code: Optional[str] = None
    execution_time: Optional[float] = None
    timestamp: Optional[datetime] = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.utcnow()


@dataclass
class IndexInfo:
    """索引信息模型"""

    name: str
    doc_count: int
    size_in_bytes: int
    health: str
    status: str
    aliases: List[str]


@dataclass
class DocumentResult:
    """文档操作结果模型"""

    id: str
    index: str
    version: int
    result: str  # created, updated, deleted
    found: bool = True
