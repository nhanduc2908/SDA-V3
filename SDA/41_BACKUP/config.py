# config.py - 41_BACKUP
from dataclasses import dataclass
@dataclass
class 41_BACKUPConfig:
    name: str = "41_BACKUP"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
