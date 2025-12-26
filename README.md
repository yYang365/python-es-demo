# Elasticsearch客户端增强

企业级Python Elasticsearch客户端，提供完整的CRUD操作、健壮的错误处理、结构化日志记录和全面的测试覆盖。

## 特性

- 🔗 **连接管理**: 可靠的连接管理，支持重试和自动重连
- 📊 **索引管理**: 完整的索引生命周期管理
- 📝 **文档操作**: CRUD操作、批量操作、版本控制
- 🔍 **查询引擎**: 支持各种查询和聚合操作
- 🛡️ **错误处理**: 健壮的错误处理和降级策略
- 📋 **结构化日志**: JSON格式的日志记录
- ⚙️ **配置管理**: 灵活的配置管理，支持热重载
- 💊 **健康监控**: 系统和集群健康状态监控
- ⚡ **异步支持**: 全面的异步操作支持
- 🧪 **测试覆盖**: 单元测试和基于属性的测试

## 快速开始

### 环境要求

- Python >= 3.10
- Docker & Docker Compose (用于本地Elasticsearch)
- [uv](https://github.com/astral-sh/uv) (推荐的包管理器)

### 安装

```bash
# 克隆项目
git clone <repository-url>
cd elasticsearch-client-enhancement

# 安装依赖
make install-dev

# 设置开发环境
make setup-dev
```

### 启动Elasticsearch

```bash
# 启动Elasticsearch和Kibana
make docker-up

# 查看日志
make docker-logs
```

- **Elasticsearch**: http://localhost:9200
- **Kibana**: http://localhost:5601

### 运行示例

```bash
# 运行基础示例
make run-example

# 或直接运行
uv run python main.py
```

## 项目结构

```
elasticsearch-client-enhancement/
├── src/elasticsearch_client/          # 主要源代码
│   ├── core/                         # 核心基础设施组件
│   │   ├── es_client.py             # Elasticsearch连接管理
│   │   ├── config_manager.py        # 配置管理
│   │   └── logger.py                # 结构化日志
│   ├── managers/                     # 业务层管理器
│   │   ├── index_manager.py         # 索引管理
│   │   ├── document_manager.py      # 文档管理
│   │   ├── query_engine.py          # 查询引擎
│   │   └── health_monitor.py        # 健康监控
│   ├── models/                       # 数据模型
│   │   ├── config_models.py         # 配置模型
│   │   ├── response_models.py       # 响应模型
│   │   └── error_models.py          # 错误模型
│   ├── utils/                        # 工具函数
│   │   ├── retry.py                 # 重试机制
│   │   ├── degradation.py           # 降级策略
│   │   └── validators.py            # 验证工具
│   └── client.py                     # 主客户端类
├── tests/                            # 测试代码
│   ├── unit/                        # 单元测试
│   ├── property/                    # 基于属性的测试
│   ├── integration/                 # 集成测试
│   └── conftest.py                  # pytest配置
├── config/                          # 配置文件
│   ├── default.yaml                 # 默认配置
│   ├── development.yaml             # 开发环境配置
│   └── production.yaml              # 生产环境配置
├── docs/                            # 文档
├── .github/workflows/               # CI/CD配置
└── docker-compose.yml               # Docker配置
```

## 开发

### 运行测试

```bash
# 运行所有测试
make test

# 运行特定类型的测试
make test-unit          # 单元测试
make test-property      # 基于属性的测试
make test-integration   # 集成测试

# 生成覆盖率报告
make test-coverage
```

### 代码质量

```bash
# 代码格式化
make format

# 代码检查
make lint

# 类型检查
make type-check
```

### 文档

```bash
# 生成文档
make docs
```

## 配置

系统支持多种配置方式，按优先级排序：

1. 环境变量
2. 配置文件 (YAML/JSON)
3. 默认值

### 环境变量示例

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑配置
ES_HOST=localhost:9200
LOG_LEVEL=DEBUG
ENVIRONMENT=development
```

### 配置文件示例

```yaml
# config/development.yaml
elasticsearch:
  hosts:
    - "http://localhost:9200"
  timeout: 30

logging:
  level: "DEBUG"
  format: "json"

health:
  check_interval: 10
```

## API使用示例

### 基本操作

```python
import asyncio
from elasticsearch_client import ElasticsearchClient

async def main():
    # 创建客户端
    client = ElasticsearchClient()
    
    # 连接
    await client.connect()
    
    # 索引管理
    await client.index_manager.create_index("my-index")
    
    # 文档操作
    doc = {"title": "测试", "content": "内容"}
    result = await client.document_manager.index_document("my-index", doc)
    
    # 查询
    results = await client.query_engine.search("my-index", {
        "match": {"title": "测试"}
    })
    
    # 清理
    await client.disconnect()

asyncio.run(main())
```

### 批量操作

```python
# 批量插入文档
documents = [
    {"title": f"文档{i}", "content": f"内容{i}"}
    for i in range(1000)
]

result = await client.document_manager.bulk_index("my-index", documents)
```

### 复合查询

```python
# 复合查询
query = {
    "bool": {
        "must": [
            {"match": {"title": "重要"}},
            {"range": {"timestamp": {"gte": "2024-01-01"}}}
        ]
    }
}

results = await client.query_engine.search("my-index", query)
```

## 贡献

欢迎贡献！请查看 [贡献指南](CONTRIBUTING.md) 了解详情。

### 开发流程

1. Fork项目
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建Pull Request

## 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 支持

- 📖 [文档](https://elasticsearch-client-enhancement.readthedocs.io/)
- 🐛 [问题报告](https://github.com/your-org/elasticsearch-client-enhancement/issues)
- 💬 [讨论](https://github.com/your-org/elasticsearch-client-enhancement/discussions)
