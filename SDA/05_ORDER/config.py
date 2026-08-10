# config.py - 05_ORDER
from dataclasses import dataclass
@dataclass
class 05_ORDERConfig:
    name: str = "05_ORDER"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
