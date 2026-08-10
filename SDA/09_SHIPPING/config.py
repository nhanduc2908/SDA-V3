# config.py - 09_SHIPPING
from dataclasses import dataclass
@dataclass
class 09_SHIPPINGConfig:
    name: str = "09_SHIPPING"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
