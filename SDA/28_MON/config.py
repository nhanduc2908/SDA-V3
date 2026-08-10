# config.py - 28_MON
from dataclasses import dataclass
@dataclass
class 28_MONConfig:
    name: str = "28_MON"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
