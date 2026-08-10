# config.py - 02_API
from dataclasses import dataclass
@dataclass
class 02_APIConfig:
    name: str = "02_API"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
