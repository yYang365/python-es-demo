"""
验证工具

提供配置和查询验证功能。
"""

import re
from typing import Any, Dict, List


def validate_config(config: Dict[str, Any]) -> List[str]:
    """
    验证配置有效性

    Args:
        config: 配置字典

    Returns:
        List[str]: 验证错误列表
    """
    errors = []

    # 验证Elasticsearch配置
    es_config = config.get("elasticsearch", {})
    if not es_config.get("hosts"):
        errors.append("Elasticsearch hosts配置缺失")

    # 验证日志配置
    log_config = config.get("logging", {})
    valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
    if log_config.get("level", "INFO").upper() not in valid_levels:
        errors.append(f"无效的日志级别: {log_config.get('level')}")

    # 验证健康监控配置
    health_config = config.get("health", {})
    check_interval = health_config.get("check_interval", 30)
    if not isinstance(check_interval, int) or check_interval <= 0:
        errors.append("健康检查间隔必须是正整数")

    return errors


def validate_query(query: Dict[str, Any]) -> bool:
    """
    验证查询语法

    Args:
        query: 查询字典

    Returns:
        bool: 查询是否有效
    """
    if not isinstance(query, dict):
        return False

    # 基本查询类型验证
    valid_query_types = [
        "match",
        "match_all",
        "term",
        "terms",
        "range",
        "bool",
        "exists",
        "wildcard",
        "regexp",
    ]

    # 检查是否包含有效的查询类型
    for key in query.keys():
        if key in valid_query_types:
            return True

    return False


def validate_index_name(name: str) -> bool:
    """
    验证索引名称

    Args:
        name: 索引名称

    Returns:
        bool: 名称是否有效
    """
    if not name or not isinstance(name, str):
        return False

    # Elasticsearch索引名称规则
    # - 小写字母
    # - 不能包含特殊字符
    # - 不能以 . _ + - 开头
    pattern = r"^[a-z0-9][a-z0-9._-]*$"

    if not re.match(pattern, name):
        return False

    # 不能是保留名称
    reserved_names = [".", ".."]
    if name in reserved_names:
        return False

    return True


def validate_document(document: Dict[str, Any]) -> List[str]:
    """
    验证文档结构

    Args:
        document: 文档字典

    Returns:
        List[str]: 验证错误列表
    """
    errors = []

    if not isinstance(document, dict):
        errors.append("文档必须是字典类型")
        return errors

    if not document:
        errors.append("文档不能为空")

    # 检查字段名称
    for key in document.keys():
        if not isinstance(key, str):
            errors.append(f"字段名必须是字符串: {key}")
        elif key.startswith("_"):
            errors.append(f"字段名不能以下划线开头: {key}")

    return errors
