# config.py - 14_LOG
from dataclasses import dataclass
@dataclass
class 14_LOGConfig:
    name: str = "14_LOG"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
