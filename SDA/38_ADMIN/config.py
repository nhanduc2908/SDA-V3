# config.py - 38_ADMIN
from dataclasses import dataclass
@dataclass
class 38_ADMINConfig:
    name: str = "38_ADMIN"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
