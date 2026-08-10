# config.py - 06_PAYMENT
from dataclasses import dataclass
@dataclass
class 06_PAYMENTConfig:
    name: str = "06_PAYMENT"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
