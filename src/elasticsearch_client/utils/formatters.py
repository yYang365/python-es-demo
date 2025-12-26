"""
格式化工具

提供响应和错误格式化功能。
"""

import json
from datetime import datetime
from typing import Any, Dict, Optional


def format_response(
    data: Any, success: bool = True, error: Optional[str] = None
) -> Dict[str, Any]:
    """
    格式化API响应

    Args:
        data: 响应数据
        success: 是否成功
        error: 错误信息

    Returns:
        Dict[str, Any]: 格式化后的响应
    """
    response = {
        "success": success,
        "timestamp": datetime.utcnow().isoformat(),
        "data": data if success else None,
        "error": error if not success else None,
    }

    return response


def format_error(
    error_code: str, message: str, context: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    格式化错误响应

    Args:
        error_code: 错误代码
        message: 错误消息
        context: 错误上下文

    Returns:
        Dict[str, Any]: 格式化后的错误
    """
    error_response = {
        "error_code": error_code,
        "message": message,
        "timestamp": datetime.utcnow().isoformat(),
        "context": context or {},
    }

    return error_response


def format_index_info(index_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    格式化索引信息

    Args:
        index_data: 原始索引数据

    Returns:
        Dict[str, Any]: 格式化后的索引信息
    """
    return {
        "name": index_data.get("index", ""),
        "status": index_data.get("status", "unknown"),
        "health": index_data.get("health", "unknown"),
        "doc_count": index_data.get("docs", {}).get("count", 0),
        "size_in_bytes": index_data.get("store", {}).get("size_in_bytes", 0),
        "aliases": list(index_data.get("aliases", {}).keys()),
    }


def format_search_results(results: Dict[str, Any]) -> Dict[str, Any]:
    """
    格式化搜索结果

    Args:
        results: 原始搜索结果

    Returns:
        Dict[str, Any]: 格式化后的搜索结果
    """
    hits = results.get("hits", {})

    return {
        "total": hits.get("total", {}).get("value", 0),
        "max_score": hits.get("max_score"),
        "documents": [
            {
                "id": hit.get("_id"),
                "index": hit.get("_index"),
                "score": hit.get("_score"),
                "source": hit.get("_source", {}),
            }
            for hit in hits.get("hits", [])
        ],
        "aggregations": results.get("aggregations", {}),
    }


def format_bulk_results(results: Dict[str, Any]) -> Dict[str, Any]:
    """
    格式化批量操作结果

    Args:
        results: 原始批量操作结果

    Returns:
        Dict[str, Any]: 格式化后的批量结果
    """
    items = results.get("items", [])

    successful = 0
    failed = 0
    errors = []

    for item in items:
        for operation, result in item.items():
            if result.get("status", 0) < 400:
                successful += 1
            else:
                failed += 1
                errors.append(
                    {
                        "operation": operation,
                        "id": result.get("_id"),
                        "error": result.get("error", {}),
                    }
                )

    return {
        "total": len(items),
        "successful": successful,
        "failed": failed,
        "errors": errors,
        "took": results.get("took", 0),
    }
