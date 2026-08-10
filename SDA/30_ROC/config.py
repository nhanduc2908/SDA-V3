# config.py - 30_ROC
from dataclasses import dataclass
@dataclass
class 30_ROCConfig:
    name: str = "30_ROC"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
