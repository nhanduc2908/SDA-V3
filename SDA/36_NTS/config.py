# config.py - 36_NTS
from dataclasses import dataclass
@dataclass
class 36_NTSConfig:
    name: str = "36_NTS"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
