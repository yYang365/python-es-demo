"""
配置数据模型

定义系统配置相关的数据结构。
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class ElasticsearchConfig:
    """Elasticsearch连接配置"""

    hosts: List[str]
    username: Optional[str] = None
    password: Optional[str] = None
    use_ssl: bool = False
    verify_certs: bool = True
    timeout: int = 30
    max_retries: int = 3
    retry_on_timeout: bool = True


@dataclass
class RetryConfig:
    """重试策略配置"""

    max_attempts: int = 3
    backoff_factor: float = 2.0
    max_backoff: float = 60.0
    retry_on_status: List[int] = None

    def __post_init__(self):
        if self.retry_on_status is None:
            self.retry_on_status = [502, 503, 504]


@dataclass
class LoggingConfig:
    """日志记录配置"""

    level: str = "INFO"
    format: str = "json"
    file_path: Optional[str] = None
    max_file_size: str = "10MB"
    backup_count: int = 5


@dataclass
class HealthConfig:
    """健康监控配置"""

    check_interval: int = 30
    alert_thresholds: Dict[str, Any] = None
    notification_endpoints: List[str] = None

    def __post_init__(self):
        if self.alert_thresholds is None:
            self.alert_thresholds = {"response_time": 5.0, "error_rate": 0.05}
        if self.notification_endpoints is None:
            self.notification_endpoints = []
