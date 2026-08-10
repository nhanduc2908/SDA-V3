# config.py - 21_MEDIA
from dataclasses import dataclass
@dataclass
class 21_MEDIAConfig:
    name: str = "21_MEDIA"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
