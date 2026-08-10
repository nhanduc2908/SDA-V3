# config.py - 17_SCHEDULER
from dataclasses import dataclass
@dataclass
class 17_SCHEDULERConfig:
    name: str = "17_SCHEDULER"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
