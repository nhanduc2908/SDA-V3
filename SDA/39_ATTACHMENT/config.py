# config.py - 39_ATTACHMENT
from dataclasses import dataclass
@dataclass
class 39_ATTACHMENTConfig:
    name: str = "39_ATTACHMENT"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
