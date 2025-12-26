#!/usr/bin/env python3
"""
Elasticsearch客户端增强 - 主示例

这个文件保持向后兼容性，同时展示新的增强功能。
"""

import asyncio
import sys
from pathlib import Path

# 添加src目录到Python路径以支持开发模式
sys.path.insert(0, str(Path(__file__).parent / "src"))

# 导入原始的elasticsearch库用于对比
from elasticsearch import Elasticsearch

# 导入新的增强客户端
from elasticsearch_client import ElasticsearchClient


def legacy_example():
    """原始的示例代码（保持向后兼容）"""
    print("🔄 运行原始示例代码...")
    
    # 连接到 Elasticsearch
    # 由于我们在 compose 中设置了 xpack.security.enabled=false，可以使用 http 且无需密码
    es = Elasticsearch("http://localhost:9200")

    # 检查连接
    if es.ping():
        print("✅ 成功连接到 Elasticsearch!")
    else:
        print("❌ 连接失败！")
        return False

    # 创建索引
    index_name = "test-index"
    if not es.indices.exists(index=index_name):
        es.indices.create(index=index_name)
        print(f"📝 索引 '{index_name}' 已创建")
    else:
        print(f"ℹ️  索引 '{index_name}' 已存在")

    # 插入文档
    doc = {
        "author": "kimchy",
        "text": "Elasticsearch: cool. bonsai cool.",
        "timestamp": "2024-01-01T12:00:00"
    }
    resp = es.index(index=index_name, document=doc)
    print(f"📄 文档插入结果: {resp['result']}")

    # 强制刷新以立即可见
    es.indices.refresh(index=index_name)

    # 查询文档
    resp = es.search(index=index_name, query={"match_all": {}})
    print(f"🔍 查询到 {resp['hits']['total']['value']} 条文档:")
    for hit in resp['hits']['hits']:
        print(f"   - {hit['_source']}")
    
    return True


async def enhanced_example():
    """新的增强客户端示例"""
    print("\n🚀 运行增强客户端示例...")
    
    # 配置增强客户端
    config = {
        "elasticsearch": {
            "hosts": ["http://localhost:9200"],
            "timeout": 30
        },
        "logging": {
            "level": "INFO",
            "format": "json"
        },
        "health": {
            "check_interval": 30
        }
    }
    
    try:
        # 使用异步上下文管理器
        async with ElasticsearchClient(config) as client:
            print("✅ 增强客户端连接成功")
            
            # 获取系统健康状态
            health = await client.get_health_status()
            print(f"💊 系统健康状态: {health['status']}")
            
            # 创建索引（带错误处理）
            index_name = "enhanced-test-index"
            try:
                result = await client.index_manager.create_index(
                    index_name,
                    mapping={
                        "properties": {
                            "title": {"type": "text"},
                            "content": {"type": "text"},
                            "timestamp": {"type": "date"}
                        }
                    }
                )
                print(f"📝 增强索引创建: {result}")
            except Exception as e:
                print(f"⚠️  索引创建警告: {e}")
            
            # 批量插入文档
            documents = [
                {
                    "title": f"增强文档 {i}",
                    "content": f"这是第 {i} 个使用增强客户端创建的文档",
                    "timestamp": "2024-01-01T12:00:00"
                }
                for i in range(1, 6)
            ]
            
            bulk_result = await client.document_manager.bulk_index(index_name, documents)
            print(f"📦 批量插入结果: 成功 {len(bulk_result['items'])} 个文档")
            
            # 执行复合查询
            complex_query = {
                "bool": {
                    "must": [
                        {"match": {"title": "增强"}},
                        {"range": {"timestamp": {"gte": "2024-01-01"}}}
                    ]
                }
            }
            
            search_results = await client.query_engine.search(
                index_name, 
                complex_query,
                size=10
            )
            print(f"🔍 复合查询结果: {search_results['hits']['total']['value']} 个匹配")
            
            # 获取详细的索引统计
            stats = await client.index_manager.get_index_stats(index_name)
            print(f"📊 索引统计: {stats['doc_count']} 文档, {stats['size_in_bytes']} 字节")
            
            # 清理测试索引
            await client.index_manager.delete_index(index_name, confirm=True)
            print(f"🗑️  清理完成: 删除索引 {index_name}")
            
        print("✨ 增强客户端示例完成!")
        return True
        
    except Exception as e:
        print(f"❌ 增强客户端错误: {e}")
        return False


async def main():
    """主函数"""
    print("🎯 Elasticsearch客户端增强 - 功能对比演示")
    print("=" * 60)
    
    # 运行原始示例
    legacy_success = legacy_example()
    
    # 运行增强示例
    enhanced_success = await enhanced_example()
    
    print("\n" + "=" * 60)
    print("📋 总结:")
    print(f"   原始客户端: {'✅ 成功' if legacy_success else '❌ 失败'}")
    print(f"   增强客户端: {'✅ 成功' if enhanced_success else '❌ 失败'}")
    
    if enhanced_success:
        print("\n🎉 增强功能包括:")
        print("   • 异步操作支持")
        print("   • 结构化日志记录")
        print("   • 健康状态监控")
        print("   • 批量操作优化")
        print("   • 错误处理和重试")
        print("   • 配置管理")
        print("   • 类型安全")
    
    return 0 if (legacy_success and enhanced_success) else 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
