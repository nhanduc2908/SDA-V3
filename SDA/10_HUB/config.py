# config.py - HUB
from dataclasses import dataclass
@dataclass
class HUBConfig:
    name: str = "HUB"
    version: str = "1.0.0"
    debug: bool = False
    max_retries: int = 3
    timeout: int = 30
    heartbeat_interval: int = 60
