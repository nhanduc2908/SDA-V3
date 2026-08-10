# config.py - 29_NOC
from dataclasses import dataclass
@dataclass
class 29_NOCConfig:
    name: str = "29_NOC"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
