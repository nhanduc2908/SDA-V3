# config.py - 11_NOTIFICATION
from dataclasses import dataclass
@dataclass
class 11_NOTIFICATIONConfig:
    name: str = "11_NOTIFICATION"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
