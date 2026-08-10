# config.py - 26_ROLE
from dataclasses import dataclass
@dataclass
class 26_ROLEConfig:
    name: str = "26_ROLE"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
