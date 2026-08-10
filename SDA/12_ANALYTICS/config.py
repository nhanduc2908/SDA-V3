# config.py - 12_ANALYTICS
from dataclasses import dataclass
@dataclass
class 12_ANALYTICSConfig:
    name: str = "12_ANALYTICS"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
