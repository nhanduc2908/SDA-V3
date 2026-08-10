# config.py - 25_PERMISSION
from dataclasses import dataclass
@dataclass
class 25_PERMISSIONConfig:
    name: str = "25_PERMISSION"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
