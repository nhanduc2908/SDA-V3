# config.py - 23_WORKFLOW
from dataclasses import dataclass
@dataclass
class 23_WORKFLOWConfig:
    name: str = "23_WORKFLOW"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
