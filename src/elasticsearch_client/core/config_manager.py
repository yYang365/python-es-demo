"""
配置管理器

管理系统配置，支持多种配置源和热重载。
"""

import json
import os
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional
import threading
import time

import yaml
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


class ConfigFileHandler(FileSystemEventHandler):
    """配置文件变更处理器"""
    
    def __init__(self, config_manager: 'Config_Manager'):
        self.config_manager = config_manager
        
    def on_modified(self, event):
        """文件修改时的回调"""
        if not event.is_directory and event.src_path in self.config_manager._watched_files:
            # 延迟重载，避免频繁触发
            time.sleep(0.1)
            self.config_manager.reload_config()


class Config_Manager:
    """
    配置管理器

    支持从环境变量、YAML文件、JSON文件加载配置，
    并提供配置验证和热重载功能。
    """

    def __init__(self, config_path: Optional[str] = None):
        """
        初始化配置管理器

        Args:
            config_path: 配置文件路径
        """
        self.config_path = config_path
        self.config: Dict[str, Any] = {}
        self.watchers: List[Callable] = []
        self._watched_files: List[str] = []
        self._observer: Optional[Observer] = None
        self._lock = threading.RLock()
        
        # 加载配置
        self._load_default_config()
        self.load_config()

    def _load_default_config(self) -> None:
        """加载默认配置"""
        self.config = {
            "elasticsearch": {
                "hosts": ["http://localhost:9200"],
                "username": None,
                "password": None,
                "use_ssl": False,
                "verify_certs": True,
                "timeout": 30,
                "max_retries": 3,
                "retry_on_timeout": True,
            },
            "retry": {
                "max_attempts": 3,
                "backoff_factor": 2.0,
                "max_backoff": 60.0,
                "retry_on_status": [502, 503, 504],
            },
            "logging": {
                "level": "INFO",
                "format": "json",
                "file_path": None,
                "max_file_size": "10MB",
                "backup_count": 5,
            },
            "health": {
                "check_interval": 30,
                "alert_thresholds": {
                    "response_time": 5.0,
                    "error_rate": 0.05,
                },
                "notification_endpoints": [],
            },
            "performance": {
                "bulk_size": 1000,
                "scroll_size": 1000,
                "scroll_timeout": "5m",
                "connection_pool_size": 10,
            },
        }

    def load_config(self) -> Dict[str, Any]:
        """
        加载配置，按优先级合并
        
        优先级顺序（从低到高）：
        1. 默认配置
        2. config/default.yaml
        3. 环境特定配置文件 (config/{ENV}.yaml)
        4. 用户指定配置文件
        5. 环境变量

        Returns:
            Dict[str, Any]: 合并后的配置
        """
        with self._lock:
            # 1. 从默认配置文件加载
            self._load_file_config("config/default.yaml")
            
            # 2. 从环境特定配置文件加载
            env = os.getenv("ENV", "development")
            env_config_path = f"config/{env}.yaml"
            self._load_file_config(env_config_path)
            
            # 3. 从用户指定配置文件加载
            if self.config_path:
                self._load_file_config(self.config_path)
            
            # 4. 从环境变量加载
            self._load_env_config()
            
            return self.config

    def _load_file_config(self, file_path: str) -> None:
        """
        从文件加载配置
        
        Args:
            file_path: 配置文件路径
        """
        path = Path(file_path)
        if not path.exists():
            return
            
        try:
            with open(path, 'r', encoding='utf-8') as f:
                if path.suffix.lower() in ['.yaml', '.yml']:
                    file_config = yaml.safe_load(f) or {}
                elif path.suffix.lower() == '.json':
                    file_config = json.load(f)
                else:
                    return
                    
            # 深度合并配置
            self._deep_merge(self.config, file_config)
            
            # 记录监听的文件
            abs_path = str(path.absolute())
            if abs_path not in self._watched_files:
                self._watched_files.append(abs_path)
                
        except Exception as e:
            # 配置文件加载失败时记录错误但不中断程序
            print(f"Warning: Failed to load config file {file_path}: {e}")

    def _load_env_config(self) -> None:
        """从环境变量加载配置"""
        # Elasticsearch配置
        if os.getenv("ES_HOSTS"):
            hosts = os.getenv("ES_HOSTS").split(",")
            self.config["elasticsearch"]["hosts"] = [h.strip() for h in hosts]
        
        if os.getenv("ES_USERNAME"):
            self.config["elasticsearch"]["username"] = os.getenv("ES_USERNAME")
            
        if os.getenv("ES_PASSWORD"):
            self.config["elasticsearch"]["password"] = os.getenv("ES_PASSWORD")
            
        if os.getenv("ES_USE_SSL"):
            self.config["elasticsearch"]["use_ssl"] = os.getenv("ES_USE_SSL").lower() == "true"
            
        if os.getenv("ES_VERIFY_CERTS"):
            self.config["elasticsearch"]["verify_certs"] = os.getenv("ES_VERIFY_CERTS").lower() == "true"
            
        if os.getenv("ES_TIMEOUT"):
            try:
                self.config["elasticsearch"]["timeout"] = int(os.getenv("ES_TIMEOUT"))
            except ValueError:
                pass
                
        if os.getenv("ES_MAX_RETRIES"):
            try:
                self.config["elasticsearch"]["max_retries"] = int(os.getenv("ES_MAX_RETRIES"))
            except ValueError:
                pass
        
        # 日志配置
        if os.getenv("LOG_LEVEL"):
            self.config["logging"]["level"] = os.getenv("LOG_LEVEL")
            
        if os.getenv("LOG_FORMAT"):
            self.config["logging"]["format"] = os.getenv("LOG_FORMAT")
            
        if os.getenv("LOG_FILE_PATH"):
            self.config["logging"]["file_path"] = os.getenv("LOG_FILE_PATH")
        
        # 健康检查配置
        if os.getenv("HEALTH_CHECK_INTERVAL"):
            try:
                self.config["health"]["check_interval"] = int(os.getenv("HEALTH_CHECK_INTERVAL"))
            except ValueError:
                pass

    def _deep_merge(self, base: Dict[str, Any], update: Dict[str, Any]) -> None:
        """
        深度合并字典
        
        Args:
            base: 基础字典
            update: 更新字典
        """
        for key, value in update.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._deep_merge(base[key], value)
            else:
                base[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        """
        获取配置值

        Args:
            key: 配置键，支持点分隔的嵌套键
            default: 默认值

        Returns:
            Any: 配置值
        """
        with self._lock:
            keys = key.split(".")
            value = self.config

            for k in keys:
                if isinstance(value, dict) and k in value:
                    value = value[k]
                else:
                    return default

            return value

    def set(self, key: str, value: Any) -> None:
        """
        设置配置值
        
        Args:
            key: 配置键，支持点分隔的嵌套键
            value: 配置值
        """
        with self._lock:
            keys = key.split(".")
            config = self.config
            
            # 导航到最后一级的父级
            for k in keys[:-1]:
                if k not in config:
                    config[k] = {}
                config = config[k]
            
            # 设置值
            config[keys[-1]] = value

    def validate_config(self) -> List[str]:
        """
        验证配置有效性

        Returns:
            List[str]: 验证错误列表
        """
        errors = []
        
        # 验证Elasticsearch配置
        es_config = self.config.get("elasticsearch", {})
        
        if not es_config.get("hosts"):
            errors.append("elasticsearch.hosts is required")
        elif not isinstance(es_config["hosts"], list):
            errors.append("elasticsearch.hosts must be a list")
        elif not all(isinstance(host, str) for host in es_config["hosts"]):
            errors.append("elasticsearch.hosts must contain only strings")
            
        if "timeout" in es_config:
            timeout = es_config["timeout"]
            if not isinstance(timeout, (int, float)) or timeout <= 0:
                errors.append("elasticsearch.timeout must be a positive number")
                
        if "max_retries" in es_config:
            max_retries = es_config["max_retries"]
            if not isinstance(max_retries, int) or max_retries < 0:
                errors.append("elasticsearch.max_retries must be a non-negative integer")
        
        # 验证日志配置
        log_config = self.config.get("logging", {})
        
        if "level" in log_config:
            level = log_config["level"]
            valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
            if level not in valid_levels:
                errors.append(f"logging.level must be one of {valid_levels}")
                
        if "format" in log_config:
            format_type = log_config["format"]
            valid_formats = ["json", "text"]
            if format_type not in valid_formats:
                errors.append(f"logging.format must be one of {valid_formats}")
        
        # 验证健康检查配置
        health_config = self.config.get("health", {})
        
        if "check_interval" in health_config:
            interval = health_config["check_interval"]
            if not isinstance(interval, (int, float)) or interval <= 0:
                errors.append("health.check_interval must be a positive number")
        
        # 验证重试配置
        retry_config = self.config.get("retry", {})
        
        if "max_attempts" in retry_config:
            max_attempts = retry_config["max_attempts"]
            if not isinstance(max_attempts, int) or max_attempts < 1:
                errors.append("retry.max_attempts must be a positive integer")
                
        if "backoff_factor" in retry_config:
            backoff_factor = retry_config["backoff_factor"]
            if not isinstance(backoff_factor, (int, float)) or backoff_factor < 1:
                errors.append("retry.backoff_factor must be >= 1")
                
        if "max_backoff" in retry_config:
            max_backoff = retry_config["max_backoff"]
            if not isinstance(max_backoff, (int, float)) or max_backoff <= 0:
                errors.append("retry.max_backoff must be a positive number")
        
        return errors

    def watch_config_changes(self, callback: Callable[[Dict[str, Any]], None]) -> None:
        """
        监听配置变化

        Args:
            callback: 变化回调函数，接收新配置作为参数
        """
        self.watchers.append(callback)

    def start_watching(self) -> None:
        """开始监听配置文件变化"""
        if self._observer is not None:
            return
            
        self._observer = Observer()
        handler = ConfigFileHandler(self)
        
        # 监听所有配置文件所在的目录
        watched_dirs = set()
        for file_path in self._watched_files:
            dir_path = str(Path(file_path).parent)
            if dir_path not in watched_dirs:
                watched_dirs.add(dir_path)
                self._observer.schedule(handler, dir_path, recursive=False)
        
        self._observer.start()

    def stop_watching(self) -> None:
        """停止监听配置文件变化"""
        if self._observer is not None:
            self._observer.stop()
            self._observer.join()
            self._observer = None

    def reload_config(self) -> None:
        """
        热重载配置
        """
        old_config = self.config.copy()
        
        # 重新加载配置
        self._load_default_config()
        self.load_config()
        
        # 通知所有监听器
        for callback in self.watchers:
            try:
                callback(self.config)
            except Exception as e:
                print(f"Error in config change callback: {e}")
        
        print(f"Configuration reloaded. Changed keys: {self._get_changed_keys(old_config, self.config)}")

    def _get_changed_keys(self, old_config: Dict[str, Any], new_config: Dict[str, Any], prefix: str = "") -> List[str]:
        """
        获取变更的配置键
        
        Args:
            old_config: 旧配置
            new_config: 新配置
            prefix: 键前缀
            
        Returns:
            List[str]: 变更的键列表
        """
        changed_keys = []
        
        # 检查新增和修改的键
        for key, value in new_config.items():
            full_key = f"{prefix}.{key}" if prefix else key
            
            if key not in old_config:
                changed_keys.append(f"added: {full_key}")
            elif isinstance(value, dict) and isinstance(old_config[key], dict):
                changed_keys.extend(self._get_changed_keys(old_config[key], value, full_key))
            elif old_config[key] != value:
                changed_keys.append(f"modified: {full_key}")
        
        # 检查删除的键
        for key in old_config:
            if key not in new_config:
                full_key = f"{prefix}.{key}" if prefix else key
                changed_keys.append(f"removed: {full_key}")
        
        return changed_keys

    def get_all_config(self) -> Dict[str, Any]:
        """
        获取完整配置
        
        Returns:
            Dict[str, Any]: 完整配置字典
        """
        with self._lock:
            return self.config.copy()

    def __enter__(self):
        """上下文管理器入口"""
        self.start_watching()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.stop_watching()
