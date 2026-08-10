# config.py - 24_RULE
from dataclasses import dataclass
@dataclass
class 24_RULEConfig:
    name: str = "24_RULE"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
