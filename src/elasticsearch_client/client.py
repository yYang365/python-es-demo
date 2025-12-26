"""
主要的Elasticsearch客户端类

这是系统的主入口点，集成所有管理器组件并提供统一的API接口。
"""

from typing import Any, Dict, Optional

from .core.config_manager import Config_Manager
from .core.es_client import ES_Client
from .core.logger import Logger
from .managers.document_manager import Document_Manager
from .managers.health_monitor import Health_Monitor
from .managers.index_manager import Index_Manager
from .managers.query_engine import Query_Engine


class ElasticsearchClient:
    """
    企业级Elasticsearch客户端

    提供完整的Elasticsearch操作功能，包括连接管理、索引管理、
    文档操作、查询执行、健康监控等。
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        初始化Elasticsearch客户端

        Args:
            config: 配置字典，如果为None则使用默认配置
        """
        # 初始化配置管理器
        self.config_manager = Config_Manager()
        if config:
            self.config_manager.config.update(config)

        # 初始化日志记录器
        self.logger = Logger(
            "elasticsearch_client", self.config_manager.config.get("logging", {})
        )

        # 初始化ES客户端
        self.es_client = ES_Client(self.config_manager.config.get("elasticsearch", {}))

        # 初始化管理器组件
        self.index_manager = Index_Manager(self.es_client, self.logger)
        self.document_manager = Document_Manager(self.es_client, self.logger)
        self.query_engine = Query_Engine(self.es_client, self.logger)
        self.health_monitor = Health_Monitor(
            self.es_client, self.logger, self.config_manager.config.get("health", {})
        )

        self.logger.info("Elasticsearch客户端初始化完成")

    async def connect(self) -> bool:
        """
        连接到Elasticsearch集群

        Returns:
            bool: 连接是否成功
        """
        self.logger.info("正在连接到Elasticsearch集群...")
        success = await self.es_client.connect()

        if success:
            self.logger.info("成功连接到Elasticsearch集群")
            # 启动健康监控
            await self.health_monitor.start_monitoring()
        else:
            self.logger.error("连接到Elasticsearch集群失败")

        return success

    async def disconnect(self) -> None:
        """
        断开与Elasticsearch集群的连接
        """
        self.logger.info("正在断开Elasticsearch连接...")

        # 停止健康监控
        await self.health_monitor.stop_monitoring()

        # 断开ES连接
        await self.es_client.disconnect()

        self.logger.info("已断开Elasticsearch连接")

    def is_connected(self) -> bool:
        """
        检查是否已连接到Elasticsearch

        Returns:
            bool: 是否已连接
        """
        return self.es_client.is_connected()

    async def get_health_status(self) -> Dict[str, Any]:
        """
        获取系统健康状态

        Returns:
            Dict[str, Any]: 健康状态信息
        """
        return await self.health_monitor.get_health_status()

    def get_config(self) -> Dict[str, Any]:
        """
        获取当前配置

        Returns:
            Dict[str, Any]: 当前配置
        """
        return self.config_manager.config.copy()

    async def __aenter__(self):
        """异步上下文管理器入口"""
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """异步上下文管理器出口"""
        await self.disconnect()
