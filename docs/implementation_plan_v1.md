# Python ES 客户端开发计划 (uv 管理)

## 目标描述
使用 `uv` 初始化 Python 项目，安装 `elasticsearch` 客户端，并编写示例代码以连接到本地运行的 Elasticsearch 实例。

## 拟议变更
### 项目初始化
- 在当前目录 (`/home/yyang/Workspaces/python-es`) 运行 `uv init`。
- 运行 `uv add elasticsearch` 安装依赖 (版本 8.x 以匹配 ES 8.12.0)。

### 代码实现
#### [NEW] [main.py](file:///home/yyang/Workspaces/python-es/main.py)
- 连接到 `http://localhost:9200`。
- 创建一个测试索引 `test-index`。
- 插入一条文档。
- 查询并打印结果。

## 验证计划
### 自动化测试
- 运行 `uv run main.py`。
- 检查控制台输出是否显示插入和查询成功。
