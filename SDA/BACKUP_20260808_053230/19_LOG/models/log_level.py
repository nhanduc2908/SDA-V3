\"\"\"
LOG LEVEL - Mức độ log
\"\"\"

from enum import Enum


class LogLevel(str, Enum):
    \"\"\"Mức độ log\"\"\"
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"
    
    @classmethod
    def get_priority(cls, level: str) -> int:
        \"\"\"Lấy độ ưu tiên\"\"\"
        priorities = {
            "DEBUG": 0,
            "INFO": 1,
            "WARNING": 2,
            "ERROR": 3,
            "CRITICAL": 4
        }
        return priorities.get(level.upper(), 0)
    
    @classmethod
    def get_color(cls, level: str) -> str:
        \"\"\"Lấy màu sắc\"\"\"
        colors = {
            "DEBUG": "#808080",
            "INFO": "#2196F3",
            "WARNING": "#FF9800",
            "ERROR": "#F44336",
            "CRITICAL": "#D32F2F"
        }
        return colors.get(level.upper(), "#000000")
