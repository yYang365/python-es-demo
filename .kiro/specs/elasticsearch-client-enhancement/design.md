# 设计文档

## 概述

本设计文档描述了一个增强的Python Elasticsearch客户端系统的架构和实现方案。该系统基于现有的基础示例项目进行扩展，提供企业级的功能包括连接管理、完整的CRUD操作、健壮的错误处理、结构化日志记录和全面的测试覆盖。

系统采用模块化设计，每个组件职责明确，支持异步操作以提高性能，并遵循Python最佳实践。

## 架构

### 整体架构

系统采用分层架构模式，从底层到顶层分为：

```mermaid
graph TB
    A[应用层 - API接口] --> B[业务层 - 管理器组件]
    B --> C[服务层 - 核心服务]
    C --> D[基础设施层 - ES客户端/配置/日志]
    
    subgraph "业务层组件"
        B1[Index_Manager]
        B2[Document_Manager] 
        B3[Query_Engine]
        B4[Health_Monitor]
    end
    
    subgraph "基础设施组件"
        D1[ES_Client]
        D2[Config_Manager]
        D3[Logger]
        D4[Connection_Pool]
    end
    
    B --> B1
    B --> B2
    B --> B3
    B --> B4
    
    C --> D1
    C --> D2
    C --> D3
    C --> D4
```

### 核心设计原则

1. **单一职责**: 每个组件专注于特定功能领域
2. **依赖注入**: 通过构造函数注入依赖，便于测试和扩展
3. **异步优先**: 支持异步操作以提高并发性能
4. **配置驱动**: 通过配置文件和环境变量控制行为
5. **可观测性**: 全面的日志记录和监控指标

## 组件和接口

### ES_Client (连接管理器)

负责管理与Elasticsearch集群的连接，包括连接池、重试策略和健康检查。

```python
from typing import Optional, Dict, Any, List
from elasticsearch import AsyncElasticsearch
import asyncio

class ES_Client:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.client: Optional[AsyncElasticsearch] = None
        self.connection_pool = None
        self.retry_config = config.get('retry', {})
        
    async def connect(self) -> bool:
        """建立ES连接，实施重试策略"""
        pass
        
    async def disconnect(self) -> None:
        """优雅关闭连接"""
        pass
        
    async def ping(self) -> bool:
        """检查连接状态"""
        pass
        
    async def get_cluster_health(self) -> Dict[str, Any]:
        """获取集群健康状态"""
        pass
        
    def is_connected(self) -> bool:
        """检查是否已连接"""
        pass
```

### Index_Manager (索引管理器)

提供完整的索引生命周期管理功能。

```python
from typing import Dict, Any, Optional, List

class Index_Manager:
    def __init__(self, es_client: ES_Client, logger: Logger):
        self.es_client = es_client
        self.logger = logger
        
    async def create_index(self, 
                          name: str, 
                          mapping: Optional[Dict[str, Any]] = None,
                          settings: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """创建索引，支持自定义映射和设置"""
        pass
        
    async def delete_index(self, name: str, confirm: bool = False) -> Dict[str, Any]:
        """删除索引，需要明确确认"""
        pass
        
    async def update_mapping(self, name: str, mapping: Dict[str, Any]) -> Dict[str, Any]:
        """更新索引映射，验证兼容性"""
        pass
        
    async def get_index_stats(self, name: str) -> Dict[str, Any]:
        """获取索引统计信息"""
        pass
        
    async def create_alias(self, alias: str, indices: List[str]) -> Dict[str, Any]:
        """创建索引别名"""
        pass
        
    async def list_indices(self) -> List[Dict[str, Any]]:
        """列出所有索引"""
        pass
```

### Document_Manager (文档管理器)

处理文档的CRUD操作，支持批量操作和版本控制。

```python
from typing import Dict, Any, List, Optional, Union

class Document_Manager:
    def __init__(self, es_client: ES_Client, logger: Logger):
        self.es_client = es_client
        self.logger = logger
        
    async def index_document(self, 
                           index: str, 
                           document: Dict[str, Any],
                           doc_id: Optional[str] = None,
                           version: Optional[int] = None) -> Dict[str, Any]:
        """索引单个文档"""
        pass
        
    async def bulk_index(self, 
                        index: str, 
                        documents: List[Dict[str, Any]]) -> Dict[str, Any]:
        """批量索引文档"""
        pass
        
    async def get_document(self, 
                          index: str, 
                          doc_id: str) -> Optional[Dict[str, Any]]:
        """获取文档"""
        pass
        
    async def update_document(self, 
                            index: str, 
                            doc_id: str,
                            update: Dict[str, Any],
                            version: Optional[int] = None) -> Dict[str, Any]:
        """更新文档"""
        pass
        
    async def delete_document(self, 
                            index: str, 
                            doc_id: str) -> Dict[str, Any]:
        """删除文档"""
        pass
```

### Query_Engine (查询引擎)

执行各种类型的Elasticsearch查询和聚合。

```python
from typing import Dict, Any, List, Optional, AsyncGenerator

class Query_Engine:
    def __init__(self, es_client: ES_Client, logger: Logger):
        self.es_client = es_client
        self.logger = logger
        
    async def search(self, 
                    index: str, 
                    query: Dict[str, Any],
                    size: int = 10,
                    from_: int = 0) -> Dict[str, Any]:
        """执行搜索查询"""
        pass
        
    async def scroll_search(self, 
                           index: str, 
                           query: Dict[str, Any],
                           scroll_size: int = 1000) -> AsyncGenerator[Dict[str, Any], None]:
        """滚动查询大量数据"""
        pass
        
    async def aggregate(self, 
                       index: str, 
                       aggs: Dict[str, Any]) -> Dict[str, Any]:
        """执行聚合查询"""
        pass
        
    async def count(self, 
                   index: str, 
                   query: Optional[Dict[str, Any]] = None) -> int:
        """计数查询"""
        pass
        
    def validate_query(self, query: Dict[str, Any]) -> bool:
        """验证查询语法"""
        pass
```

### Config_Manager (配置管理器)

管理系统配置，支持多种配置源和热重载。

```python
from typing import Dict, Any, Optional
import yaml
import json
import os

class Config_Manager:
    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path
        self.config: Dict[str, Any] = {}
        self.watchers = []
        
    def load_config(self) -> Dict[str, Any]:
        """加载配置，按优先级合并"""
        pass
        
    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值"""
        pass
        
    def validate_config(self) -> List[str]:
        """验证配置有效性"""
        pass
        
    def watch_config_changes(self, callback) -> None:
        """监听配置变化"""
        pass
        
    def reload_config(self) -> None:
        """热重载配置"""
        pass
```

### Logger (结构化日志记录器)

提供结构化的JSON日志记录功能。

```python
import logging
import json
from typing import Dict, Any, Optional
from datetime import datetime

class Logger:
    def __init__(self, name: str, config: Dict[str, Any]):
        self.name = name
        self.config = config
        self.logger = logging.getLogger(name)
        self._setup_logger()
        
    def _setup_logger(self) -> None:
        """配置结构化日志记录器"""
        pass
        
    def info(self, message: str, **kwargs) -> None:
        """记录INFO级别日志"""
        pass
        
    def error(self, message: str, error: Optional[Exception] = None, **kwargs) -> None:
        """记录ERROR级别日志"""
        pass
        
    def warning(self, message: str, **kwargs) -> None:
        """记录WARNING级别日志"""
        pass
        
    def debug(self, message: str, **kwargs) -> None:
        """记录DEBUG级别日志"""
        pass
        
    def _format_log(self, level: str, message: str, **kwargs) -> str:
        """格式化为JSON日志"""
        pass
```

### Health_Monitor (健康监控器)

监控系统和ES集群的健康状态。

```python
from typing import Dict, Any, List, Callable
import asyncio
from datetime import datetime

class Health_Monitor:
    def __init__(self, es_client: ES_Client, logger: Logger, config: Dict[str, Any]):
        self.es_client = es_client
        self.logger = logger
        self.config = config
        self.health_checks: List[Callable] = []
        self.metrics: Dict[str, Any] = {}
        
    async def start_monitoring(self) -> None:
        """启动健康监控"""
        pass
        
    async def stop_monitoring(self) -> None:
        """停止健康监控"""
        pass
        
    async def check_cluster_health(self) -> Dict[str, Any]:
        """检查ES集群健康状态"""
        pass
        
    async def check_connection_pool(self) -> Dict[str, Any]:
        """检查连接池状态"""
        pass
        
    def add_health_check(self, check_func: Callable) -> None:
        """添加自定义健康检查"""
        pass
        
    async def get_health_status(self) -> Dict[str, Any]:
        """获取整体健康状态"""
        pass
        
    def record_metric(self, name: str, value: Any) -> None:
        """记录性能指标"""
        pass
```

## 数据模型

### 配置模型

```python
from dataclasses import dataclass
from typing import Dict, Any, List, Optional

@dataclass
class ElasticsearchConfig:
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
    max_attempts: int = 3
    backoff_factor: float = 2.0
    max_backoff: float = 60.0
    retry_on_status: List[int] = None

@dataclass
class LoggingConfig:
    level: str = "INFO"
    format: str = "json"
    file_path: Optional[str] = None
    max_file_size: str = "10MB"
    backup_count: int = 5

@dataclass
class HealthConfig:
    check_interval: int = 30
    alert_thresholds: Dict[str, Any] = None
    notification_endpoints: List[str] = None
```

### 响应模型

```python
from dataclasses import dataclass
from typing import Any, Optional, Dict, List
from datetime import datetime

@dataclass
class OperationResult:
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None
    error_code: Optional[str] = None
    execution_time: Optional[float] = None
    timestamp: datetime = None

@dataclass
class IndexInfo:
    name: str
    doc_count: int
    size_in_bytes: int
    health: str
    status: str
    aliases: List[str]

@dataclass
class DocumentResult:
    id: str
    index: str
    version: int
    result: str  # created, updated, deleted
    found: bool = True
```

## 正确性属性

*属性是一个特征或行为，应该在系统的所有有效执行中保持为真——本质上是关于系统应该做什么的正式声明。属性作为人类可读规范和机器可验证正确性保证之间的桥梁。*

### 属性 1: 连接建立和验证
*对于任何* 有效的ES配置，当系统启动并建立连接时，应该成功连接到Elasticsearch并验证集群健康状态
**验证需求: 1.1, 1.3**

### 属性 2: 指数退避重试策略
*对于任何* 连接失败的情况，ES_Client应该按照指数退避策略进行重试，每次重试的间隔时间应该是前一次的指数倍
**验证需求: 1.2**

### 属性 3: 自动重连机制
*对于任何* 连接断开的情况，ES_Client应该自动尝试重连并在日志中记录状态变化
**验证需求: 1.4**

### 属性 4: 配置加载一致性
*对于任何* 配置源（环境变量、YAML文件、JSON文件），Config_Manager应该能够正确加载配置参数并按优先级合并
**验证需求: 1.5, 7.1, 7.2**

### 属性 5: 索引创建幂等性
*对于任何* 索引创建请求，Index_Manager应该创建具有指定映射和设置的索引，如果索引已存在则返回适当状态而不是错误
**验证需求: 2.1, 2.2**

### 属性 6: 映射兼容性验证
*对于任何* 索引映射更新请求，Index_Manager应该验证新映射与现有映射的兼容性，拒绝不兼容的更新
**验证需求: 2.3**

### 属性 7: 安全删除确认
*对于任何* 索引删除请求，Index_Manager应该要求明确的确认参数，没有确认时拒绝删除操作
**验证需求: 2.4**

### 属性 8: 别名管理正确性
*对于任何* 别名创建和管理操作，Index_Manager应该正确建立别名与索引的映射关系
**验证需求: 2.5**

### 属性 9: 统计信息准确性
*对于任何* 索引，Index_Manager提供的统计信息应该准确反映索引的实际状态（文档数量、大小等）
**验证需求: 2.6**

### 属性 10: 文档操作返回值
*对于任何* 文档插入操作，Document_Manager应该验证文档结构并返回有效的文档ID和操作结果
**验证需求: 3.1**

### 属性 11: 批量操作优化
*对于任何* 批量文档操作，Document_Manager应该使用Elasticsearch的bulk API而不是单个操作来优化性能
**验证需求: 3.2**

### 属性 12: 文档更新灵活性
*对于任何* 文档更新请求，Document_Manager应该支持部分更新和完整替换两种模式
**验证需求: 3.3**

### 属性 13: 删除操作确认
*对于任何* 文档删除操作，Document_Manager应该确认删除并返回明确的结果状态
**验证需求: 3.4**

### 属性 14: 操作错误详情
*对于任何* 失败的文档操作，Document_Manager应该提供详细的错误信息包括错误类型和原因
**验证需求: 3.5**

### 属性 15: 版本控制冲突处理
*对于任何* 并发文档更新，Document_Manager应该通过版本控制机制检测和处理冲突
**验证需求: 3.6**

### 属性 16: 基本查询支持
*对于任何* 基本查询类型（match、term、range），Query_Engine应该正确执行并返回预期结果
**验证需求: 4.1**

### 属性 17: 复合查询逻辑
*对于任何* bool查询组合，Query_Engine应该正确处理must、should、must_not等逻辑组合
**验证需求: 4.2**

### 属性 18: 聚合计算准确性
*对于任何* 聚合查询，Query_Engine应该返回准确的聚合结果
**验证需求: 4.3**

### 属性 19: 大数据集分页
*对于任何* 大量查询结果，Query_Engine应该支持分页和滚动查询来处理大数据集
**验证需求: 4.4**

### 属性 20: 查询语法验证
*对于任何* 无效的查询语法，Query_Engine应该返回清晰的错误信息而不是崩溃
**验证需求: 4.5**

### 属性 21: 性能分析提供
*对于任何* 查询执行，Query_Engine应该提供性能分析信息和优化建议
**验证需求: 4.6**

### 属性 22: 网络错误重试
*对于任何* 网络错误，系统应该实施重试机制并在日志中记录详细的错误信息
**验证需求: 5.1**

### 属性 23: 集群不可用处理
*对于任何* ES集群不可用的情况，系统应该返回明确的错误状态和建议的操作步骤
**验证需求: 5.2**

### 属性 24: 超时资源清理
*对于任何* 请求超时，系统应该取消操作并正确释放相关资源
**验证需求: 5.3**

### 属性 25: 认证错误清晰性
*对于任何* 认证失败，系统应该提供清晰的认证错误信息而不是模糊的错误
**验证需求: 5.4**

### 属性 26: 资源不足降级
*对于任何* 资源不足的情况，系统应该实施预定义的降级策略而不是直接失败
**验证需求: 5.5**

### 属性 27: 错误标准化
*对于任何* 错误类型，系统应该返回标准化的错误代码和一致格式的错误消息
**验证需求: 5.6**

### 属性 28: 操作日志完整性
*对于任何* 系统操作，Logger应该记录操作类型、参数和执行时间等完整信息
**验证需求: 6.1**

### 属性 29: 错误日志详细性
*对于任何* 系统错误，Logger应该记录完整的错误堆栈和上下文信息
**验证需求: 6.2**

### 属性 30: 性能警告阈值
*对于任何* 超出性能阈值的操作，Logger应该记录性能警告信息
**验证需求: 6.3**

### 属性 31: 日志级别过滤
*对于任何* 日志级别设置，Logger应该正确过滤和输出相应级别的日志信息
**验证需求: 6.4**

### 属性 32: JSON日志格式
*对于任何* 日志输出，Logger应该生成有效的JSON格式结构化日志
**验证需求: 6.5**

### 属性 33: 日志轮转机制
*对于任何* 日志文件大小超限，Logger应该正确执行日志轮转和归档策略
**验证需求: 6.6**

### 属性 34: 配置优先级解决
*对于任何* 配置冲突，Config_Manager应该按照预定义的优先级（环境变量 > 配置文件 > 默认值）解决冲突
**验证需求: 7.3**

### 属性 35: 配置验证启动检查
*对于任何* 无效配置，Config_Manager应该在系统启动时验证并报告具体的配置错误
**验证需求: 7.4**

### 属性 36: 配置热重载
*对于任何* 配置文件变更，Config_Manager应该能够热重载配置而无需重启应用
**验证需求: 7.5**

### 属性 37: 定期健康检查
*对于任何* 运行中的系统，Health_Monitor应该按照配置的间隔定期检查ES集群状态
**验证需求: 8.1**

### 属性 38: 异常状态告警
*对于任何* 集群状态异常，Health_Monitor应该及时发送告警通知
**验证需求: 8.2**

### 属性 39: 资源监控准确性
*对于任何* 系统资源，Health_Monitor应该准确监控连接池状态和资源使用情况
**验证需求: 8.3**

### 属性 40: 健康检查端点
*对于任何* 外部健康检查请求，Health_Monitor应该提供准确的系统健康状态信息
**验证需求: 8.4**

### 属性 41: 性能指标记录
*对于任何* 系统操作，Health_Monitor应该记录相关的性能指标和趋势数据
**验证需求: 8.5**

### 属性 42: 自定义检查规则
*对于任何* 自定义健康检查规则，Health_Monitor应该正确执行并报告检查结果
**验证需求: 8.6**

### 属性 43: API响应格式一致性
*对于任何* API方法调用，应该返回一致的响应格式（成功/失败状态、数据结构、错误信息）
**验证需求: 10.3**

### 属性 44: 异步操作支持
*对于任何* 支持异步的API方法，应该能够正确处理异步调用并返回适当的异步对象
**验证需求: 10.4**

### 属性 45: 向后兼容性保证
*对于任何* 旧版本API调用，系统应该保持向后兼容并在使用弃用功能时发出警告
**验证需求: 10.6**

## 错误处理

### 错误分类体系

系统定义了以下错误分类和标准化错误代码：

#### 连接错误 (1000-1099)
- `ES_CONNECTION_FAILED` (1001): 无法连接到Elasticsearch集群
- `ES_CONNECTION_TIMEOUT` (1002): 连接超时
- `ES_CONNECTION_LOST` (1003): 连接意外断开
- `ES_AUTH_FAILED` (1004): 认证失败

#### 索引错误 (1100-1199)
- `INDEX_NOT_FOUND` (1101): 索引不存在
- `INDEX_ALREADY_EXISTS` (1102): 索引已存在
- `MAPPING_INCOMPATIBLE` (1103): 映射不兼容
- `INDEX_DELETE_DENIED` (1104): 索引删除被拒绝（缺少确认）

#### 文档错误 (1200-1299)
- `DOCUMENT_NOT_FOUND` (1201): 文档不存在
- `DOCUMENT_INVALID` (1202): 文档格式无效
- `VERSION_CONFLICT` (1203): 文档版本冲突
- `BULK_OPERATION_FAILED` (1204): 批量操作部分失败

#### 查询错误 (1300-1399)
- `QUERY_SYNTAX_ERROR` (1301): 查询语法错误
- `QUERY_TIMEOUT` (1302): 查询超时
- `AGGREGATION_FAILED` (1303): 聚合操作失败

#### 配置错误 (1400-1499)
- `CONFIG_INVALID` (1401): 配置无效
- `CONFIG_MISSING` (1402): 缺少必需配置
- `CONFIG_CONFLICT` (1403): 配置冲突

#### 系统错误 (1500-1599)
- `RESOURCE_EXHAUSTED` (1501): 资源耗尽
- `INTERNAL_ERROR` (1502): 内部系统错误
- `SERVICE_UNAVAILABLE` (1503): 服务不可用

### 错误处理策略

#### 重试策略
```python
@dataclass
class RetryPolicy:
    max_attempts: int = 3
    backoff_factor: float = 2.0
    max_backoff: float = 60.0
    retry_on_errors: List[str] = None  # 错误代码列表
    
    def should_retry(self, error_code: str, attempt: int) -> bool:
        """判断是否应该重试"""
        pass
        
    def get_backoff_delay(self, attempt: int) -> float:
        """计算退避延迟时间"""
        pass
```

#### 降级策略
```python
class DegradationManager:
    def __init__(self, config: Dict[str, Any]):
        self.strategies = {
            'ES_CONNECTION_FAILED': self._fallback_to_cache,
            'RESOURCE_EXHAUSTED': self._reduce_batch_size,
            'QUERY_TIMEOUT': self._simplify_query
        }
    
    async def handle_degradation(self, error_code: str, context: Dict[str, Any]) -> Any:
        """执行降级策略"""
        pass
```

## 测试策略

### 双重测试方法

系统采用单元测试和基于属性的测试相结合的方法：

#### 单元测试
- **目的**: 验证特定示例、边界情况和错误条件
- **覆盖范围**: 每个组件的核心功能
- **工具**: pytest + pytest-asyncio
- **模拟**: 使用unittest.mock进行外部依赖隔离

#### 基于属性的测试
- **目的**: 验证通用属性在所有输入中的正确性
- **工具**: Hypothesis库
- **配置**: 每个属性测试最少100次迭代
- **标签格式**: `# Feature: elasticsearch-client-enhancement, Property {number}: {property_text}`

### 测试环境配置

#### 测试ES实例
```yaml
# docker-compose.test.yml
services:
  elasticsearch-test:
    image: docker.elastic.co/elasticsearch/elasticsearch:8.12.0
    environment:
      - discovery.type=single-node
      - xpack.security.enabled=false
      - "ES_JAVA_OPTS=-Xms256m -Xmx256m"
    ports:
      - "9201:9200"
```

#### 测试数据生成
```python
from hypothesis import strategies as st

# 生成测试数据的策略
index_names = st.text(min_size=1, max_size=50, alphabet=st.characters(whitelist_categories=('Ll', 'Lu', 'Nd')))
documents = st.dictionaries(
    keys=st.text(min_size=1, max_size=20),
    values=st.one_of(st.text(), st.integers(), st.floats(), st.booleans())
)
queries = st.dictionaries(
    keys=st.sampled_from(['match', 'term', 'range', 'bool']),
    values=st.dictionaries(st.text(), st.text())
)
```

### 性能基准测试

```python
import pytest
import time
from typing import List

class PerformanceBenchmark:
    def __init__(self, es_client: ES_Client):
        self.es_client = es_client
        
    @pytest.mark.benchmark
    async def test_bulk_indexing_performance(self, benchmark):
        """基准测试批量索引性能"""
        documents = self._generate_test_documents(1000)
        
        result = await benchmark(
            self.es_client.document_manager.bulk_index,
            'test-index',
            documents
        )
        
        assert result['errors'] == False
        assert len(result['items']) == 1000
        
    def _generate_test_documents(self, count: int) -> List[Dict[str, Any]]:
        """生成测试文档"""
        pass
```

### 集成测试

```python
@pytest.mark.integration
class TestElasticsearchIntegration:
    async def test_full_document_lifecycle(self, es_client):
        """测试完整的文档生命周期"""
        # 创建索引
        index_result = await es_client.index_manager.create_index('test-index')
        assert index_result['acknowledged'] == True
        
        # 插入文档
        doc = {'title': 'Test Document', 'content': 'This is a test'}
        insert_result = await es_client.document_manager.index_document('test-index', doc)
        doc_id = insert_result['_id']
        
        # 查询文档
        search_result = await es_client.query_engine.search('test-index', {'match_all': {}})
        assert search_result['hits']['total']['value'] == 1
        
        # 更新文档
        update_result = await es_client.document_manager.update_document(
            'test-index', doc_id, {'content': 'Updated content'}
        )
        assert update_result['result'] == 'updated'
        
        # 删除文档
        delete_result = await es_client.document_manager.delete_document('test-index', doc_id)
        assert delete_result['result'] == 'deleted'
        
        # 清理索引
        await es_client.index_manager.delete_index('test-index', confirm=True)
```

### 测试覆盖率要求

- **最低代码覆盖率**: 90%
- **分支覆盖率**: 85%
- **属性测试覆盖**: 所有45个正确性属性
- **集成测试**: 覆盖主要用户场景

### 持续集成配置

```yaml
# .github/workflows/test.yml
name: Test Suite
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    services:
      elasticsearch:
        image: docker.elastic.co/elasticsearch/elasticsearch:8.12.0
        env:
          discovery.type: single-node
          xpack.security.enabled: false
        ports:
          - 9200:9200
    
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: |
          pip install uv
          uv sync
      
      - name: Run unit tests
        run: uv run pytest tests/unit/ -v --cov=src --cov-report=xml
      
      - name: Run property tests
        run: uv run pytest tests/property/ -v --hypothesis-show-statistics
      
      - name: Run integration tests
        run: uv run pytest tests/integration/ -v
        env:
          ES_HOST: localhost:9200
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
```