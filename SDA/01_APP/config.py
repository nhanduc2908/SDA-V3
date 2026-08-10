# config.py - 01_APP
from dataclasses import dataclass
@dataclass
class 01_APPConfig:
    name: str = "01_APP"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
