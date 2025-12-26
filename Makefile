# Elasticsearch客户端增强项目Makefile

.PHONY: help install install-dev test test-unit test-property test-integration lint format type-check clean docker-up docker-down docs

# 默认目标
help:
	@echo "可用的命令:"
	@echo "  install      - 安装项目依赖"
	@echo "  install-dev  - 安装开发依赖"
	@echo "  test         - 运行所有测试"
	@echo "  test-unit    - 运行单元测试"
	@echo "  test-property - 运行基于属性的测试"
	@echo "  test-integration - 运行集成测试"
	@echo "  lint         - 运行代码检查"
	@echo "  format       - 格式化代码"
	@echo "  type-check   - 运行类型检查"
	@echo "  clean        - 清理临时文件"
	@echo "  docker-up    - 启动Elasticsearch和Kibana"
	@echo "  docker-down  - 停止Docker服务"
	@echo "  docs         - 生成文档"

# 安装依赖
install:
	uv sync

install-dev:
	uv sync --extra dev --extra test --extra docs

# 测试命令
test: test-unit test-property test-integration

test-unit:
	uv run pytest tests/unit/ -v

test-property:
	uv run pytest tests/property/ -v --hypothesis-show-statistics

test-integration:
	uv run pytest tests/integration/ -v

test-coverage:
	uv run pytest --cov=src --cov-report=html --cov-report=term

# 代码质量
lint:
	uv run flake8 src tests
	uv run black --check src tests
	uv run isort --check-only src tests

format:
	uv run black src tests
	uv run isort src tests

type-check:
	uv run mypy src

# 清理
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/
	rm -rf dist/
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/

# Docker管理
docker-up:
	docker compose up -d

docker-down:
	docker compose down

docker-logs:
	docker compose logs -f

# 文档
docs:
	cd docs && uv run sphinx-build -b html . _build/html

# 开发环境设置
setup-dev: install-dev
	uv run pre-commit install
	cp .env.example .env
	@echo "开发环境设置完成！"
	@echo "请编辑 .env 文件以配置您的环境变量"

# 运行示例
run-example:
	uv run python main.py

# 构建包
build:
	uv build

# 发布到PyPI (需要配置认证)
publish:
	uv publish