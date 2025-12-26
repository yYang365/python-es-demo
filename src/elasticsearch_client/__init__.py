"""
Enhanced Elasticsearch Client Package

This package provides an enterprise-grade Python Elasticsearch client with
comprehensive functionality including connection management, CRUD operations,
robust error handling, structured logging, and comprehensive testing coverage.
"""

from .client import ElasticsearchClient
from .core.config_manager import Config_Manager
from .core.logger import Logger

__all__ = ["ElasticsearchClient", "Config_Manager", "Logger"]

__version__ = "0.1.0"
