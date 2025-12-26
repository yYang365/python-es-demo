"""
结构化日志记录器

提供结构化的JSON日志记录功能。
"""

import json
import logging
from datetime import datetime
from typing import Any, Dict, Optional


class Logger:
    """
    结构化日志记录器

    提供JSON格式的结构化日志记录，支持不同日志级别和轮转策略。
    """

    def __init__(self, name: str, config: Dict[str, Any]):
        """
        初始化日志记录器

        Args:
            name: 日志记录器名称
            config: 日志配置
        """
        self.name = name
        self.config = config
        self.logger = logging.getLogger(name)
        self._setup_logger()

    def _setup_logger(self) -> None:
        """配置结构化日志记录器"""
        level = self.config.get("level", "INFO")
        self.logger.setLevel(getattr(logging, level.upper()))

        # 创建控制台处理器
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter("%(message)s")
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def info(self, message: str, **kwargs) -> None:
        """
        记录INFO级别日志

        Args:
            message: 日志消息
            **kwargs: 额外的上下文信息
        """
        log_data = self._format_log("INFO", message, **kwargs)
        self.logger.info(log_data)

    def error(self, message: str, error: Optional[Exception] = None, **kwargs) -> None:
        """
        记录ERROR级别日志

        Args:
            message: 日志消息
            error: 异常对象
            **kwargs: 额外的上下文信息
        """
        if error:
            kwargs["error_type"] = type(error).__name__
            kwargs["error_message"] = str(error)

        log_data = self._format_log("ERROR", message, **kwargs)
        self.logger.error(log_data)

    def warning(self, message: str, **kwargs) -> None:
        """
        记录WARNING级别日志

        Args:
            message: 日志消息
            **kwargs: 额外的上下文信息
        """
        log_data = self._format_log("WARNING", message, **kwargs)
        self.logger.warning(log_data)

    def debug(self, message: str, **kwargs) -> None:
        """
        记录DEBUG级别日志

        Args:
            message: 日志消息
            **kwargs: 额外的上下文信息
        """
        log_data = self._format_log("DEBUG", message, **kwargs)
        self.logger.debug(log_data)

    def _format_log(self, level: str, message: str, **kwargs) -> str:
        """
        格式化为JSON日志

        Args:
            level: 日志级别
            message: 日志消息
            **kwargs: 额外信息

        Returns:
            str: JSON格式的日志
        """
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": level,
            "logger": self.name,
            "message": message,
            **kwargs,
        }

        return json.dumps(log_entry, ensure_ascii=False)
