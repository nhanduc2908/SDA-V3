# config.py - 42_RECOVERY
from dataclasses import dataclass
@dataclass
class 42_RECOVERYConfig:
    name: str = "42_RECOVERY"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
