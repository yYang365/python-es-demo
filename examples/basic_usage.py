#!/usr/bin/env python3
"""
基本使用示例

演示如何使用增强的Elasticsearch客户端进行基本操作。
"""

import asyncio
import sys
from pathlib import Path

# 添加src目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from elasticsearch_client import ElasticsearchClient


async def main():
    """主函数"""
    print("🚀 Elasticsearch客户端增强 - 基本使用示例")
    print("=" * 50)

    # 配置客户端
    config = {
        "elasticsearch": {
            "hosts": ["http://localhost:9200"],
            "timeout": 30,
        },
        "logging": {"level": "INFO", "format": "json"},
        "health": {"check_interval": 10},
    }

    try:
        # 使用异步上下文管理器
        async with ElasticsearchClient(config) as client:
            print("✅ 成功连接到Elasticsearch集群")

            # 获取健康状态
            health = await client.get_health_status()
            print(f"📊 系统健康状态: {health['status']}")

            # 创建测试索引
            index_name = "demo-index"
            print(f"📝 创建索引: {index_name}")
            create_result = await client.index_manager.create_index(index_name)
            print(f"   结果: {create_result}")

            # 插入测试文档
            test_doc = {
                "title": "测试文档",
                "content": "这是一个使用增强客户端创建的测试文档",
                "author": "Elasticsearch客户端增强",
                "timestamp": "2024-01-01T12:00:00",
            }

            print("📄 插入测试文档")
            doc_result = await client.document_manager.index_document(
                index_name, test_doc
            )
            print(f"   文档ID: {doc_result['_id']}")

            # 执行搜索
            print("🔍 执行搜索查询")
            search_query = {"match": {"title": "测试"}}
            search_results = await client.query_engine.search(index_name, search_query)
            print(f"   找到 {search_results['hits']['total']['value']} 个结果")

            # 获取索引统计
            print("📈 获取索引统计信息")
            stats = await client.index_manager.get_index_stats(index_name)
            print(f"   文档数量: {stats['doc_count']}")
            print(f"   索引大小: {stats['size_in_bytes']} 字节")

            # 清理：删除测试索引
            print(f"🗑️  删除测试索引: {index_name}")
            delete_result = await client.index_manager.delete_index(
                index_name, confirm=True
            )
            print(f"   删除结果: {delete_result}")

            print("✨ 示例执行完成！")

    except Exception as e:
        print(f"❌ 发生错误: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)