# Elasticsearch客户端增强文档

欢迎使用Elasticsearch客户端增强项目！这是一个企业级的Python Elasticsearch客户端，提供完整的CRUD操作、健壮的错误处理、结构化日志记录和全面的测试覆盖。

## 特性

- **连接管理**: 可靠的Elasticsearch连接管理，支持重试和自动重连
- **索引管理**: 完整的索引生命周期管理功能
- **文档操作**: 支持CRUD操作、批量操作和版本控制
- **查询引擎**: 支持各种类型的查询和聚合操作
- **错误处理**: 健壮的错误处理和降级策略
- **结构化日志**: JSON格式的结构化日志记录
- **配置管理**: 灵活的配置管理，支持热重载
- **健康监控**: 系统和集群健康状态监控
- **异步支持**: 全面的异步操作支持
- **测试覆盖**: 单元测试和基于属性的测试

## 快速开始

### 安装

```bash
# 使用uv安装
uv add elasticsearch-client-enhancement

# 或使用pip安装
pip install elasticsearch-client-enhancement
```

### 基本使用

```python
import asyncio
from elasticsearch_client import ElasticsearchClient

async def main():
    # 创建客户端
    client = ElasticsearchClient({
        "elasticsearch": {
            "hosts": ["http://localhost:9200"]
        }
    })
    
    # 连接到Elasticsearch
    await client.connect()
    
    # 创建索引
    await client.index_manager.create_index("my-index")
    
    # 插入文档
    doc = {"title": "Hello", "content": "World"}
    result = await client.document_manager.index_document("my-index", doc)
    
    # 查询文档
    results = await client.query_engine.search("my-index", {"match_all": {}})
    
    # 关闭连接
    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())
```

## 目录

```{toctree}
:maxdepth: 2

installation
configuration
usage
api
testing
contributing
```