\"\"\"
SETTINGS - Cau hinh settings chung
\"\"\"

from typing import Dict, Any, Optional
from .config_manager import ConfigManager


class Settings:
    @staticmethod
    def get(name: str, default: Any = None) -> Any:
        return ConfigManager.get_config(name, default)
    
    @staticmethod
    def set(name: str, value: Any) -> None:
        ConfigManager.set_config(name, value)
    
    @property
    def database_host(self) -> str:
        return self.get('database.host', 'localhost')
    
    @property
    def database_port(self) -> int:
        return self.get('database.port', 5432)
    
    @property
    def database_name(self) -> str:
        return self.get('database.database', 'sda_db')
    
    @property
    def database_username(self) -> str:
        return self.get('database.username', 'sda_user')
    
    @property
    def database_password(self) -> str:
        return self.get('database.password', '')
    
    @property
    def database_url(self) -> str:
        host = self.database_host
        port = self.database_port
        name = self.database_name
        user = self.database_username
        password = self.database_password
        if password:
            return f"postgresql://{user}:{password}@{host}:{port}/{name}"
        return f"postgresql://{user}@{host}:{port}/{name}"
    
    @property
    def api_host(self) -> str:
        return self.get('api.host', '0.0.0.0')
    
    @property
    def api_port(self) -> int:
        return self.get('api.port', 8000)
    
    @property
    def api_debug(self) -> bool:
        return self.get('api.debug', False)
    
    @property
    def secret_key(self) -> str:
        return self.get('api.secret_key', '')
    
    @property
    def log_level(self) -> str:
        return self.get('logging.level', 'INFO')
    
    @property
    def log_file(self) -> str:
        return self.get('logging.file', 'logs/sda.log')
