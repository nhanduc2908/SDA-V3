\"\"\"
CONFIG MANAGER - Quan ly cau hinh tap trung
\"\"\"

import os
import json
from typing import Dict, Any, Optional
from pathlib import Path
from .config_loader import ConfigLoader
from .config_validator import ConfigValidator


class ConfigManager:
    _instance = None
    _config = {}
    _loaded = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not self._loaded:
            self._config = {}
            self._loaded = True
    
    @classmethod
    def load_config(cls, env: str = None) -> Dict[str, Any]:
        instance = cls()
        if env is None:
            env = os.getenv('SDA_ENV', 'development')
        
        config = {}
        config.update(ConfigLoader.load_env())
        config.update(ConfigLoader.load_json('config.json'))
        config.update(ConfigLoader.load_yaml('config.yaml'))
        config.update(ConfigLoader.load_environment(env))
        ConfigValidator.validate(config)
        instance._config = config
        return config
    
    @classmethod
    def get_config(cls, key: str = None, default: Any = None) -> Any:
        instance = cls()
        if not instance._config:
            cls.load_config()
        if key is None:
            return instance._config
        keys = key.split('.')
        value = instance._config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value
    
    @classmethod
    def set_config(cls, key: str, value: Any) -> None:
        instance = cls()
        if not instance._config:
            cls.load_config()
        keys = key.split('.')
        config = instance._config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value
    
    @classmethod
    def reload(cls) -> None:
        instance = cls()
        instance._config = {}
        instance._loaded = False
        cls.load_config()
    
    @classmethod
    def get_database_config(cls) -> Dict[str, Any]:
        return {
            'host': cls.get_config('database.host', 'localhost'),
            'port': cls.get_config('database.port', 5432),
            'username': cls.get_config('database.username', 'sda_user'),
            'password': cls.get_config('database.password', ''),
            'database': cls.get_config('database.database', 'sda_db'),
            'pool_size': cls.get_config('database.pool_size', 10),
        }
    
    @classmethod
    def get_api_config(cls) -> Dict[str, Any]:
        return {
            'host': cls.get_config('api.host', '0.0.0.0'),
            'port': cls.get_config('api.port', 8000),
            'debug': cls.get_config('api.debug', False),
            'secret_key': cls.get_config('api.secret_key', ''),
            'allowed_origins': cls.get_config('api.allowed_origins', ['*']),
            'rate_limit': cls.get_config('api.rate_limit', 100),
        }
    
    @classmethod
    def get_logging_config(cls) -> Dict[str, Any]:
        return {
            'level': cls.get_config('logging.level', 'INFO'),
            'format': cls.get_config('logging.format', '%(asctime)s - %(name)s - %(levelname)s - %(message)s'),
            'file': cls.get_config('logging.file', 'logs/sda.log'),
            'max_size': cls.get_config('logging.max_size', 10 * 1024 * 1024),
            'backup_count': cls.get_config('logging.backup_count', 5),
        }
