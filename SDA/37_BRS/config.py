# config.py - 37_BRS
from dataclasses import dataclass
@dataclass
class 37_BRSConfig:
    name: str = "37_BRS"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
