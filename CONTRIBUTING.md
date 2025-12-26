# 贡献指南

感谢您对Elasticsearch客户端增强项目的贡献兴趣！本指南将帮助您了解如何参与项目开发。

## 开发环境设置

### 前提条件

- Python >= 3.10
- Docker & Docker Compose
- [uv](https://github.com/astral-sh/uv) (推荐)
- Git

### 设置步骤

1. **Fork并克隆项目**
   ```bash
   git clone https://github.com/your-username/elasticsearch-client-enhancement.git
   cd elasticsearch-client-enhancement
   ```

2. **设置开发环境**
   ```bash
   make setup-dev
   ```

3. **启动Elasticsearch**
   ```bash
   make docker-up
   ```

4. **运行测试确保环境正常**
   ```bash
   make test
   ```

## 开发工作流

### 分支策略

- `main`: 稳定的生产代码
- `develop`: 开发分支，包含最新功能
- `feature/*`: 功能分支
- `bugfix/*`: 错误修复分支
- `hotfix/*`: 紧急修复分支

### 提交规范

使用[Conventional Commits](https://www.conventionalcommits.org/)规范：

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

类型包括：
- `feat`: 新功能
- `fix`: 错误修复
- `docs`: 文档更新
- `style`: 代码格式化
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建过程或辅助工具的变动

示例：
```
feat(query): 添加复合查询支持

实现了bool查询的must、should、must_not逻辑组合功能

Closes #123
```

### 代码质量

在提交前请确保：

1. **代码格式化**
   ```bash
   make format
   ```

2. **代码检查**
   ```bash
   make lint
   ```

3. **类型检查**
   ```bash
   make type-check
   ```

4. **测试通过**
   ```bash
   make test
   ```

### 测试要求

- 新功能必须包含单元测试
- 复杂逻辑需要基于属性的测试
- 集成测试覆盖主要用户场景
- 测试覆盖率不低于90%

### 文档要求

- 所有公共API必须有文档字符串
- 新功能需要更新相关文档
- 重大变更需要更新README和迁移指南

## Pull Request流程

1. **创建功能分支**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **开发和测试**
   - 编写代码
   - 添加测试
   - 更新文档
   - 确保所有检查通过

3. **提交更改**
   ```bash
   git add .
   git commit -m "feat: 添加新功能"
   git push origin feature/your-feature-name
   ```

4. **创建Pull Request**
   - 使用清晰的标题和描述
   - 链接相关的issue
   - 添加适当的标签
   - 请求代码审查

5. **响应反馈**
   - 及时回应审查意见
   - 进行必要的修改
   - 保持PR更新

## 代码审查

### 审查清单

- [ ] 代码符合项目风格指南
- [ ] 功能正确实现需求
- [ ] 测试覆盖充分
- [ ] 文档完整准确
- [ ] 性能影响可接受
- [ ] 安全考虑充分
- [ ] 向后兼容性保持

### 审查原则

- 保持建设性和友好的态度
- 关注代码质量而非个人偏好
- 提供具体的改进建议
- 认可好的代码实践

## 问题报告

### Bug报告

使用以下模板报告bug：

```markdown
## Bug描述
简要描述遇到的问题

## 重现步骤
1. 执行操作A
2. 执行操作B
3. 观察到错误

## 预期行为
描述应该发生什么

## 实际行为
描述实际发生了什么

## 环境信息
- Python版本：
- 项目版本：
- Elasticsearch版本：
- 操作系统：

## 附加信息
- 错误日志
- 配置文件
- 其他相关信息
```

### 功能请求

使用以下模板请求新功能：

```markdown
## 功能描述
简要描述建议的功能

## 使用场景
描述为什么需要这个功能

## 建议实现
如果有想法，描述如何实现

## 替代方案
描述考虑过的其他解决方案
```

## 发布流程

1. 更新版本号
2. 更新CHANGELOG
3. 创建发布标签
4. 构建和发布包
5. 更新文档

## 社区准则

- 尊重所有参与者
- 保持专业和友好
- 欢迎新贡献者
- 鼓励学习和成长
- 遵循开源精神

## 获取帮助

如果您需要帮助：

- 查看[文档](https://elasticsearch-client-enhancement.readthedocs.io/)
- 搜索现有[issues](https://github.com/your-org/elasticsearch-client-enhancement/issues)
- 在[讨论区](https://github.com/your-org/elasticsearch-client-enhancement/discussions)提问
- 联系维护者

感谢您的贡献！🎉