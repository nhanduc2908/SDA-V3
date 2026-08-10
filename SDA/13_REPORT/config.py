# config.py - 13_REPORT
from dataclasses import dataclass
@dataclass
class 13_REPORTConfig:
    name: str = "13_REPORT"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
